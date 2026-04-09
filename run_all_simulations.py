"""
run_all_simulations.py
----------------------
Corre las 6 configuraciones de simulación secuencialmente.
Cada simulación usa 10 threads (Ryzen 5 3600, 6c/12t, dejando 2 libres al SO).
N_STEPS = 25000 para verificación de funcionamiento (supera el paso ~16000 donde
suelen aparecer errores de reacción, sin gastar el tiempo de una corrida completa).
Una vez verificado el funcionamiento, cambiar N_STEPS al valor de producción.
"""

import os
import sys
import time
import traceback
import readdy

sys.path.append('/home/elmomis/Desktop/readdy/ready_reborn/')  # Modify this path

import structures
import simulation_elements
import post_processing
from reactions import exog
from reactions import endog
from reactions import decay_restos

# ─────────────────────────────────────────────
# Configuración global
# ─────────────────────────────────────────────
N_STEPS           = 25000   # Pasos para verificación. Cambiar para producción.
TRAJECTORY_STRIDE = 1000
POSITION_STRIDE   = 1000
OBSERVABLES_STRIDE= 1000
N_THREADS         = 10      # Óptimo para Ryzen 5 3600 corriendo secuencialmente

current_path = os.getcwd()
output_base  = os.path.join(current_path, "output_dir")

# Cada configuración: (TYPE, N, ENZYME_ARRAY, ENZYME_TYPE, nombre_descriptivo)
SIMULATIONS = [
    ('FREE', 120, None, 'endo_exo', 'FREE_endoexo_N120'),
    ('FREE',  60, None, 'endo',     'FREE_endo_N60'),
    ('FREE',  60, None, 'exo',      'FREE_exo_N60'),
    ('BLS',   12, ['endo','exo','endo','exo','endo','exo','endo','exo','endo','exo'], 'endo_exo', 'BLS_endoexo_N12'),
    ('BLS',    6, ['endo','endo','endo','endo','endo','endo','endo','endo','endo','endo'], 'endo', 'BLS_endo_N6'),
    ('BLS',    6, ['exo','exo','exo','exo','exo','exo','exo','exo','exo','exo'],  'exo',  'BLS_exo_N6'),
]

# ─────────────────────────────────────────────
# Funciones auxiliares
# ─────────────────────────────────────────────

def setup_system(TYPE):
    box = 48.0 if TYPE == 'FREE' else 48.0
    system = readdy.ReactionDiffusionSystem(
        box_size=[box, box, box],
        unit_system={"length_unit": "nanometer", "time_unit": "nanosecond"},
        periodic_boundary_conditions=[True, True, True]
    )
    return system


def add_reactions(system):
    endo_r = 2.0
    exo_r  = 2.0
    core_r = 0.5
    headA_r= 0.5

    system.reactions.add_decay(name="decaycelobiosaX", particle_type="celobiosaX", rate=100)

    # endoglucanasa
    system.topologies.add_spatial_reaction(
        'endo bindA: TopologyB(core) + TopologyC(endo) -> TopologyC(coreB--endoB) [self=true]',
        rate=0.02, radius=endo_r + core_r)
    system.topologies.add_spatial_reaction(
        'endo bindAA: TopologyC(core) + TopologyC(endo) -> TopologyC(coreB--endoB) [self=true]',
        rate=0.02, radius=endo_r + core_r)

    system.topologies.add_structural_reaction(
        name="endog1", topology_type="TopologyC",
        reaction_function=endog.endog1_reaction_function,
        rate_function=endog.endog1_rate_function)
    system.topologies.add_structural_reaction(
        name="endog2", topology_type="TopologyC",
        reaction_function=endog.endog2_reaction_function,
        rate_function=endog.endog2_rate_function)

    system.topologies.add_structural_reaction(
        name="restos1", topology_type="TopologyC",
        reaction_function=decay_restos.decayrestos_reaction_function,
        rate_function=decay_restos.decayrestos_rate_function)
    system.topologies.add_structural_reaction(
        name="restos2", topology_type="TopologyB",
        reaction_function=decay_restos.decayrestos_reaction_function,
        rate_function=decay_restos.decayrestos_rate_function)

    # exoglucanasa
    system.topologies.add_spatial_reaction(
        'exo bind A: TopologyB(headA) + TopologyC(exo) -> TopologyC(A--exoB)',
        rate=0.1, radius=exo_r + headA_r)
    system.topologies.add_spatial_reaction(
        'exo bind B: TopologyB(headB) + TopologyC(exo) -> TopologyC(B--exoB)',
        rate=0.1, radius=exo_r + headA_r)
    system.topologies.add_spatial_reaction(
        'exo bind AA: TopologyC(headA) + TopologyC(exo) -> TopologyC(A--exoB)',
        rate=0.1, radius=exo_r + headA_r)
    system.topologies.add_spatial_reaction(
        'exo bind BB: TopologyC(headB) + TopologyC(exo) -> TopologyC(B--exoB)',
        rate=0.1, radius=exo_r + headA_r)

    system.topologies.add_structural_reaction(
        name="exog1", topology_type="TopologyC",
        reaction_function=exog.exog1_reaction_function,
        rate_function=exog.exog1_rate_function)
    system.topologies.add_structural_reaction(
        name="exog2", topology_type="TopologyC",
        reaction_function=exog.exog2_reaction_function,
        rate_function=exog.exog2_rate_function)


def run_simulation(TYPE, N, ENZYME_ARRAY, ENZYME_TYPE, sim_name):
    print(f"\n{'='*60}")
    print(f"  Iniciando: {sim_name}")
    print(f"  TYPE={TYPE}  N={N}  N_STEPS={N_STEPS}")
    print(f"{'='*60}")
    t_start = time.time()

    try:
        system = setup_system(TYPE)
        particle_radii, BLScgs_particle_graph, Fs_particle_graph = structures.setup_structures(system, N, TYPE)
        add_reactions(system)

        simulation = system.simulation(kernel="CPU")
        simulation.kernel_configuration.n_threads = N_THREADS

        sim_output_dir = post_processing.create_experiment_directory(
            os.path.join(output_base, sim_name)
        )
        scripts_to_save = ['run_all_simulations.py', 'structures.py',
                           'simulation_elements.py', 'post_processing.py']
        post_processing.save_scripts(scripts_to_save, os.path.join(sim_output_dir, 'scripts'))

        os.chdir(sim_output_dir)
        simulation.output_file = 'output'
        simulation.observe.particle_positions(stride=POSITION_STRIDE, types=Fs_particle_graph)
        simulation.observe.number_of_particles(
            stride=OBSERVABLES_STRIDE,
            types=["celobiosa", "celobiosaB", "celobiosaI", "glucosa", "headB", "B", "endoB", "exoB"],
            callback=lambda n: None  # sin print en producción; cambiar a print para debug
        )
        simulation.reaction_handler = "UncontrolledApproximation"

        simulation_elements.add_crystalline_cellulose(simulation)
        simulation_elements.add_random_enzyme(
            simulation, N, TYPE,
            BLScgs_particle_graph, Fs_particle_graph,
            ENZYME_ARRAY if ENZYME_ARRAY else ['endo']*10,  # ENZYME_ARRAY solo aplica a BLS
            ENZYME_TYPE
        )

        simulation.make_checkpoints(stride=N_STEPS, output_directory="checkpoints/", max_n_saves=1)
        simulation.record_trajectory(stride=TRAJECTORY_STRIDE)
        simulation.run(n_steps=N_STEPS, timestep=1e-1)

        post_processing.post_processing(particle_radii, 'output', 'msd.csv', 'counts.csv')

        t_end = time.time()
        print(f"\n  ✓ {sim_name} completada en {(t_end - t_start)/60:.1f} min")
        print(f"  Directorio: {sim_output_dir}")
        return True

    except Exception as e:
        t_end = time.time()
        print(f"\n  ✗ {sim_name} FALLÓ en {(t_end - t_start)/60:.1f} min")
        print(f"  Error: {e}")
        traceback.print_exc()
        # Guardar el traceback en un archivo de log
        log_path = os.path.join(output_base, sim_name, "ERROR.log")
        os.makedirs(os.path.dirname(log_path), exist_ok=True)
        with open(log_path, 'w') as f:
            f.write(f"Simulación: {sim_name}\n")
            f.write(f"Error: {e}\n\n")
            traceback.print_exc(file=f)
        return False

    finally:
        os.chdir(current_path)  # Volver al directorio original siempre


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────
def main():
    os.makedirs(output_base, exist_ok=True)

    resultados = {}
    t_total = time.time()

    for TYPE, N, ENZYME_ARRAY, ENZYME_TYPE, sim_name in SIMULATIONS:
        ok = run_simulation(TYPE, N, ENZYME_ARRAY, ENZYME_TYPE, sim_name)
        resultados[sim_name] = "OK" if ok else "FALLÓ"

    print(f"\n{'='*60}")
    print("  RESUMEN FINAL")
    print(f"{'='*60}")
    for nombre, estado in resultados.items():
        simbolo = "✓" if estado == "OK" else "✗"
        print(f"  {simbolo} {nombre}: {estado}")
    print(f"\n  Tiempo total: {(time.time() - t_total)/60:.1f} min")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
