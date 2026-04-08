#%% 
# Load Libraries
import os
import readdy
import sys
sys.path.append('/home/elmomis/Desktop/readdy/ready_reborn/') # Modify this path
import structures
import simulation_elements
import post_processing
from reactions import exog
from reactions import endog
from reactions import decay_restos

#%%
# Parameters

N = 10                  # Number of enzymes 
TYPE = 'BLS'            # Type of enzymes (BLS or FREE)
N_STEPS = 100000          # Steps for the simulation, also using it as checkpoint saving point
TRAJECTORY_STRIDE = 100  # For trajectory, vmd visualization and other things
POSITION_STRIDE = 100    # For exact positions of particles, for now its only for MSD calculations
OBSERVABLES_STRIDE = 100 # For the counting of particles, a.k.a. substrate and products
ENZYME_ARRAY = ['endo', 'endo', 'endo', 'endo', 'endo', 'endo', 'endo', 'endo', 'endo', 'endo'] # Enzyme array for the cellulosome
ENZYME_TYPE = "endo" # Enzyme types for free enzyme, endo, exo or endo_exo
#SUSTRATO = 1
current_path = os.getcwd()
output_path = current_path + "/output_dir/"
#%%
# Main function to setup the system
def setup_system():
    system = readdy.ReactionDiffusionSystem(
        box_size=[48.0, 48.0, 48.0],
        unit_system={"length_unit": "nanometer", "time_unit": "nanosecond"},
        periodic_boundary_conditions=[True, True, True]
    )
    return system

def add_reactions(system):
    endo = 2.0
    exo = 2.0
    core = 0.5
    headA = 0.5
    
    system.reactions.add_decay(name = "decaycelobiosaX", particle_type = "celobiosaX", rate = 100)	# celobioseX (dummy celobiose particle formed in exoglucanse reaction) decay    
    
    ## endoglucanase ##  
    system.topologies.add_spatial_reaction('endo bindA: TopologyB(core) + TopologyC(endo) -> TopologyC(coreB--endoB) [self=true]', 
                                           rate = 0.02, radius = endo + core)  # 100 sM-1 (k1) binding of endo to core (cellulose topology B)
    system.topologies.add_spatial_reaction('endo bindAA: TopologyC(core) + TopologyC(endo) -> TopologyC(coreB--endoB) [self=true]', 
                                           rate = 0.02, radius = endo+core)	#150 # (k1) binding of endo to core (cellulose topology C)
    
    system.topologies.add_structural_reaction(name = "endog1",
    					topology_type = "TopologyC",
    					reaction_function = endog.endog1_reaction_function,
    					rate_function = endog.endog1_rate_function)  
    
    system.topologies.add_structural_reaction(name = "endog2",
    					topology_type = "TopologyC",
    					reaction_function = endog.endog2_reaction_function,
    					rate_function = endog.endog2_rate_function)   
    
    system.topologies.add_structural_reaction(name = "restos1",
    					topology_type = "TopologyC",
    					reaction_function = decay_restos.decayrestos_reaction_function,
    					rate_function = decay_restos.decayrestos_rate_function)
    
    system.topologies.add_structural_reaction(name = "restos2",
    					topology_type = "TopologyB",
    					reaction_function = decay_restos.decayrestos_reaction_function,
    					rate_function = decay_restos.decayrestos_rate_function)
    ## exoglucanase ##

    system.topologies.add_spatial_reaction('exo bind A: TopologyB(headA) + TopologyC(exo) -> TopologyC(A--exoB)', rate = 0.1,
    									   radius = exo + headA)  # (k1) binding of exo to headA (cellulose topology B)

    system.topologies.add_spatial_reaction('exo bind B: TopologyB(headB) + TopologyC(exo) -> TopologyC(B--exoB)', rate = 0.1,
    									   radius = exo + headA)  # (k1) binding of exo to headB (cellulose topology B)

    system.topologies.add_spatial_reaction('exo bind AA: TopologyC(headA) + TopologyC(exo) -> TopologyC(A--exoB)', rate = 0.1,
    									   radius = exo + headA)  # (k1) binding of exo to headA (cellulose topology C)

    system.topologies.add_spatial_reaction('exo bind BB: TopologyC(headB) + TopologyC(exo) -> TopologyC(B--exoB)', rate = 0.1,
    									   radius = exo + headA)  # (k1) binding of exo to headB (cellulose topology C)

    
    system.topologies.add_structural_reaction(name = "exog1",
    										  topology_type = "TopologyC",
    										  reaction_function = exog.exog1_reaction_function,
    										  rate_function = exog.exog1_rate_function)
    
    system.topologies.add_structural_reaction(name = "exog2",
    										  topology_type = "TopologyC",
    										  reaction_function = exog.exog2_reaction_function,
    										  rate_function = exog.exog2_rate_function)

    return

def main():
    # TODO
    # TODO Cambiar estos dos a add_sustrato y add_enzimas, que lo decida una funcion()
    # TODO Almacenar algun readme como output con cosas importantes, parametros, tipo de enzima, etc
    # TODO Posiciones iniciales de BLS
    # TODO Mas personalizacion, array enzimas, cantidad sustrato (ojo posiciones)
    # TODO Modularizar reacciones, es posible?
    # TODO CHEKCPOINTS en este mismo fichero
    # TODO Cargar exo
    # TODO posiciones prohibidas para inicializar.
    # TODO Enzima libre se separa del linker
    # TODO Conteo parece estar rari
    
    # 1
    system = setup_system()
    # 2 a 4
    particle_radii, BLScgs_particle_graph, Fs_particle_graph = structures.setup_structures(system, N, TYPE)
    # 5 
    add_reactions(system)
    # 6
    simulation = system.simulation(kernel = "CPU")
    simulation.kernel_configuration.n_threads = 2
    new_dir_path = post_processing.create_experiment_directory(output_path)
    scripts_to_save = ['maestro.py', 'structures.py', 'simulation_elements.py', 'post_processing.py']
    target_directory = new_dir_path + '/scripts'
    post_processing.save_scripts(scripts_to_save, target_directory)
    os.chdir(new_dir_path)
    simulation.output_file = 'output'
    simulation.observe.particle_positions(stride = POSITION_STRIDE, types = Fs_particle_graph)
    simulation.observe.number_of_particles(stride = OBSERVABLES_STRIDE, types = ["celobiosa", "celobiosaB", "celobiosaI", "glucosa", "headB", "B", "endoB", "exoB"], callback=lambda n: print("celobiosa, celobiosaB, celobiosaI, glucosa, headB, B, endoB, exoB", n))
    simulation.reaction_handler = "UncontrolledApproximation"
    #7.
    simulation_elements.add_crystalline_cellulose(simulation)
    simulation_elements.add_random_enzyme(simulation, N, TYPE, BLScgs_particle_graph, Fs_particle_graph, ENZYME_ARRAY, ENZYME_TYPE)
    # 8
    simulation.make_checkpoints(stride = N_STEPS, output_directory = "checkpoints/", max_n_saves = 1)
    simulation.record_trajectory(stride = TRAJECTORY_STRIDE)
    simulation.run(n_steps = N_STEPS, timestep = 1e-1)
    #9 y 10 
    post_processing.post_processing(particle_radii, 'output', 'msd.csv', 'counts.csv')
    return

if __name__ == "__main__":
    main()
