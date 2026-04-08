#%% 
# Load Libraries
import readdy

#%% 
# Structures, particles and topologies

def add_topology_species(system):
    """
    Adds topology species to the system.
    """
    cellulose_species = ["core", "coreB", "headA", "headB", "A", "B"]
    cellobiose_species = ["celobiosa", "celobiosaB", "celobiosaI"]
    enzymes_species = {
        "endo": 0.1, "endoB": 0.1, "exo": 0.1, "exoB": 0.1, "exoI": 0.1,
        "bg": 0.3, "bgB": 0.3, "J": 0.3, "cbm": 0.3, "cbmB": 0.3
    }
    products_species = {
        "celobiosaX": 1.0, "celobiosaR": 1.0, "glucosa": 1.0
    }
    
    # Add cellulose species
    for species in cellulose_species:
        system.add_topology_species(species, 0.0)
        
    # Add cellobiose species
    for species in cellobiose_species:
        system.add_topology_species(species, 1.0)
        
    # Add enzyme species
    for species, diffusion_constant in enzymes_species.items():
        system.add_topology_species(species, diffusion_constant=diffusion_constant)
        
    # Add product species
    for species, diffusion_constant in products_species.items():
        system.add_species(species, diffusion_constant=diffusion_constant)
    return


def add_topology_types(system):
    """
    Adds topology types to the system.
    """
    topology_types = ["TopologyA", "TopologyB", "TopologyC"]
    for topology in topology_types:
        system.topologies.add_type(topology)
    return


def add_BLS_species(system, N_BLScg):
    """
    Adds BLS species to the system.
    """
    BLS_particle_radii = {}
    BLScgs_particle_graph = []
    Fs_particle_graph = []
    for count in range(N_BLScg):
        # Crea una particula BLS y un solo linker F para cada BLScg
        Fs = f"F{count}"
        BLScgs = f"BLScg{count}"       
        system.add_topology_species(Fs, diffusion_constant = 0.75)
        system.add_topology_species(BLScgs, diffusion_constant = 0.75)      
        system.potentials.add_weak_interaction_piecewise_harmonic(
            Fs, BLScgs, force_constant = 10., desired_distance = 3.5, depth = 100, cutoff = 10
        )
        for enzyme in ["endo", "endoB", "exo", "exoB", "cbm", "cbmB"]:
            system.topologies.configure_harmonic_bond(Fs, enzyme, 10., 2.5)  
        BLS_particle_radii[Fs] = 0.5
        BLS_particle_radii[BLScgs] = 3
        BLScgs_particle_graph.append(BLScgs)
        Fs_particle_graph.append(Fs)    
    return BLS_particle_radii, BLScgs_particle_graph, Fs_particle_graph

def add_FREE_species(system):
    system.add_topology_species("F1", diffusion_constant = 0.75)
    for enzyme in ["endo", "endoB", "exo", "exoB", "cbm", "cbmB"]:
        system.topologies.configure_harmonic_bond("F1", enzyme, 10., 2.5) 
    return


def configure_potentials(system, particulas):
    """
    Configures harmonic bond potentials between particles.
    """
    for k1, particle1 in enumerate(particulas):
        for k2, particle2 in enumerate(list(particulas)[k1:], start=k1):
            radius_sum = particulas[particle1] + particulas[particle2]
            system.topologies.configure_harmonic_bond(particle1, particle2, 10.0, radius_sum)
    return


def add_repulsive_potentials(system, particulas):
    """
    Adds harmonic repulsion potentials between particles.
    """
    for k1, particle1 in enumerate(particulas):
        for k2, particle2 in enumerate(list(particulas)[k1:], start=k1):
            radius_sum = particulas[particle1] + particulas[particle2]
            system.potentials.add_harmonic_repulsion(particle1, particle2, 10.0, radius_sum)
    return


def add_repulsive_potentials_between_enzymes_and_cellulose(system, particulas, particulas_1):
    """
    Adds repulsive potentials between enzymes and cellulose particles.
    """
    for k1, particle1 in enumerate(particulas):
        for k2, particle2 in enumerate(particulas_1):
            radius_sum = particulas[particle1] + particulas_1[particle2]
            system.potentials.add_harmonic_repulsion(particle1, particle2, 10.0, radius_sum)
    return

def setup_structures(system, N, TYPE):
    """
    Main function to set up the system.
    """
    add_topology_species(system)
    add_topology_types(system)
    particle_radii =  {"headA": 0.5, "headB": 0.5, "core": 0.5, "coreB": 0.5, "A": 0.5, "B": 0.5,
            "endo": 2.0, "endoB": 2.0, "exo": 2.0, "exoB": 2.0, "exoI": 2.0,
            "bg": 2.0, "bgB": 2.0, "cbm": 2.0, "cbmB": 2.0, "J": 2.0, "celobiosa": 0.5,
            "celobiosaI": 0.5, "celobiosaB": 0.5, "celobiosaR": 0.5, "celobiosaX": 0.5,
            "glucosa": 0.5}
    
    # Configure potentials
    configure_potentials(system, particle_radii) 
    particulas = {"endo":2., "endoB":2., "cbm":1, "cbmB":1, "exo":2, "exoB":2, "exoI":2, "bg":1, "bgB":1, "J":1}
    
    
    if TYPE == 'BLS':
        BLS_particle_radii, BLScgs_particle_graph, Fs_particle_graph = add_BLS_species(system, N)
        particulas.update(BLS_particle_radii)
    elif TYPE == 'FREE':
        BLS_particle_radii, BLScgs_particle_graph, Fs_particle_graph = add_BLS_species(system, 0)
        add_FREE_species(system)
        particulas["F1"] = 0.5
        Fs_particle_graph.append("F1")
        
    
    add_repulsive_potentials(system, particulas)

    sustratos = {"celobiosa":0.5, "celobiosaB":0.5, "celobiosaI":0.5, "celobiosaR":0.5, "celobiosaX":0.5, "glucosa":0.5}
    particulas.update(sustratos)
    
 
    particle_radii_cellulose = {key: particle_radii[key] for key in ["headA", "A", "core", "coreB", "B", "headB"]}
    # Add repulsive potentials
    add_repulsive_potentials_between_enzymes_and_cellulose(system, particulas, particle_radii_cellulose)
    particle_radii.update(particulas)
    
    return particle_radii, BLScgs_particle_graph, Fs_particle_graph


#particle_radii =  {"headA": 0.5, "headB": 0.5, "core": 0.5, "coreB": 0.5, "A": 0.5, "B": 0.5,
#            "endo": 2.0, "endoB": 2.0, "exo": 2.0, "exoB": 2.0, "exoI": 2.0,
#            "bg": 2.0, "bgB": 2.0, "cbm": 2.0, "cbmB": 2.0, "J": 2.0, "celobiosa": 0.5,
#            "celobiosaI": 0.5, "celobiosaB": 0.5, "celobiosaR": 0.5, "celobiosaX": 0.5,
#            "glucosa": 0.5, "BLScg0": 3, "BLScg1": 3, "BLScg2": 3, "F0": 0.5, "F1": 0.5, "F2": 0.5}
