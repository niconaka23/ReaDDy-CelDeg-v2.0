#%% 
# Load Libraries
import readdy
import random
from collections import defaultdict

#%% 

def exog1_rate_function(topology):  # kcat para reaccion de exoglucanasa
	return 400

def classify_particles(topology):
    """Classify particles by type and store their indices in appropriate lists, incorporating reaction-specific logic."""
    
    vertices = topology.get_graph().get_vertices()
    
    classified_particles = {
        'core': [],
        'coreB': [],
        'endo': [],
        'endoB': [],
        'exo': [],
        'exoB': [],
        'headA': [],
        'headB': [],
        'A': [],
        'B': [],
        'cbm': [],
        'cbmB': [],
        'core_coreB': [],
        'coreB_index': [],
        'endoB_index': [],
        'A_B': [],
        'A_B_exoB': []  # Added based on func2
    }
    
    classified_particles['coreB_endoB'] = defaultdict(list)  # Use defaultdict to manage nested structure
    
    for count, v in enumerate(vertices):
        particle_type = topology.particle_type_of_vertex(v)
        
        if particle_type in ['headA', 'headB']:
            classified_particles[particle_type].append(count)
        
        elif particle_type in ['A', 'B']:
            classified_particles['A_B'].append(v)
            classified_particles[f'{particle_type}'].append(count)
        
        elif particle_type == 'core':
            classified_particles['core'].append(count)
            classified_particles['core_coreB'].append(count)
        
        elif particle_type == 'coreB':
            classified_particles['coreB'].append(v)
            classified_particles['coreB_index'].append(count)
            classified_particles['core_coreB'].append(count)
            classified_particles['coreB_endoB']['coreB'] = classified_particles['coreB']
        
        elif particle_type == 'exo':
            classified_particles['exo'].append(count)
        
        elif particle_type == 'exoB':
            classified_particles['exoB'].append(v)
            classified_particles['A_B_exoB'].append(v)
        
        elif particle_type == 'endo':
            classified_particles['endo'].append(count)
        
        elif particle_type == 'endoB':
            classified_particles['endoB'].append(v)
            classified_particles['coreB_endoB']['endoB'] = classified_particles['endoB']
            classified_particles['endoB_index'].append(count)
    
    return classified_particles

def should_change_topology_type(classified_particles):
    """Check if the topology type should be changed to 'TopologyB'."""
    return all(len(classified_particles[key]) == 0 for key in ['endoB', 'endo', 'exo', 'exoB', 'cbm', 'cbmB'])

def process_reactions(vertices, topology, recipe, classified_particles):
    exoB = classified_particles['exoB']
    core_coreB = classified_particles['core_coreB']
    A_B = classified_particles['A_B']
    headA = classified_particles['headA']
    headB = classified_particles['headB']
    coreB_index = classified_particles.get('coreB_index', [])
    endoB_index = classified_particles.get('endoB_index', [])
    core = classified_particles.get('core', [])
    #endoB = classified_particles.get('endoB', [])
    print("If 1:", len(vertices), len(core_coreB))
    if len(core_coreB) == 0 and len(vertices) > 3: # exo unida a un frag de 2 (hA-hB)
        print("If 1")
        if len(exoB) == 1:
            print("If 1.1")
            cant = len(exoB)
            reac = random.sample(range(0, len(A_B)), cant)
            for i in reac:
                z = vertices.index(exoB[i])
                for n in A_B:
                    if str(vertices[z].neighbors()[0]) == str(n) or str(vertices[z].neighbors()[1]) == str(n):
                        print("If 1.1.1")
                        if topology.particle_type_of_vertex(n) == "A":
                            print("If 1.1.1.1")
                            recipe.remove_edge(z, vertices.index(n))
                            recipe.remove_edge(vertices.index(n), headB[0])
                            recipe.change_particle_type(z, "exo")
                            recipe.change_particle_type(vertices.index(n), "celobiosa")
                            recipe.change_particle_type(headB[0], "celobiosaX")
                        elif topology.particle_type_of_vertex(n) == "B":
                            print("If 1.1.1.2")
                            recipe.remove_edge(z, vertices.index(n))
                            recipe.remove_edge(vertices.index(n), headA[0])
                            recipe.change_particle_type(z, "exo")
                            recipe.change_particle_type(vertices.index(n), "celobiosa")
                            recipe.change_particle_type(headA[0], "celobiosaX")

        elif len(exoB) == 2:
            print("If 1.2")
            z = vertices.index(exoB[0])
            y = vertices.index(exoB[1])
            for n in A_B:
                if str(vertices[z].neighbors()[0]) == str(n) or str(vertices[z].neighbors()[1]) == str(n):
                    print("If 1.2.1")
                    a = n
                    if topology.particle_type_of_vertex(a) == "A":
                        print("If 1.2.1.1")
                        for m in A_B:
                            if str(vertices[y].neighbors()[0]) == str(m) or str(vertices[y].neighbors()[1]) == str(m):
                                print("If 1.2.1.1.1")
                                b = m
                                recipe.remove_edge(z, vertices.index(a))
                                recipe.remove_edge(y, vertices.index(b))
                                recipe.remove_edge(vertices.index(a), vertices.index(b))
                                recipe.change_particle_type(z, "exo")
                                recipe.change_particle_type(y, "exo")
                                recipe.change_particle_type(vertices.index(a), "celobiosa")
                                recipe.change_particle_type(vertices.index(b), "celobiosaX")
                    if topology.particle_type_of_vertex(a) == "B":
                        print("If 1.2.1.2")
                        for m in A_B:
                            if str(vertices[y].neighbors()[0]) == str(m) or str(vertices[y].neighbors()[1]) == str(m):
                                print("If 1.2.1.2.1")
                                b = m
                                recipe.remove_edge(z, vertices.index(a))
                                recipe.remove_edge(y, vertices.index(b))
                                recipe.remove_edge(vertices.index(a), vertices.index(b))
                                recipe.change_particle_type(z, "exo")
                                recipe.change_particle_type(y, "exo")
                                recipe.change_particle_type(vertices.index(a), "celobiosa")
                                recipe.change_particle_type(vertices.index(b), "celobiosaX")
    elif len(core_coreB) == 1:
        print("If 2")
        if len(A_B) == 1:
            print("If 2.1")
            if len(coreB_index) == 0:
                print("If 2.1.1")
                cant = 1
                reac = random.sample(range(0, len(A_B)), cant)
                for i in reac:
                    z = vertices.index(exoB[i])
                    for n in A_B:
                        if str(vertices[z].neighbors()[0]) == str(n) or str(vertices[z].neighbors()[1]) == str(n):
                            print("If 2.1.1.1")
                            if topology.particle_type_of_vertex(n) == "A":
                                print("If 2.1.1.1.1")
                                recipe.remove_edge(vertices.index(n), z)
                                recipe.remove_edge(vertices.index(n), core[0])
                                recipe.remove_edge(core[0], headB[0])
                                recipe.change_particle_type(z, "exo")
                                recipe.change_particle_type(vertices.index(n), "celobiosa")
                                recipe.change_particle_type(core[0], "celobiosaX")
                                recipe.change_particle_type(headB[0], "glucosa")
                            elif topology.particle_type_of_vertex(n) == "B":
                                print("If 2.1.1.1.2")
                                recipe.remove_edge(vertices.index(n), z)
                                recipe.remove_edge(vertices.index(n), core[0])
                                recipe.remove_edge(core[0], headA[0])
                                recipe.change_particle_type(z, "exo")
                                recipe.change_particle_type(vertices.index(n), "celobiosa")
                                recipe.change_particle_type(core[0], "celobiosaX")
                                recipe.change_particle_type(headA[0], "glucosa")
            elif len(coreB_index) == 1:
                print("If 2.1.2")
                cant = 1
                reac = random.sample(range(0, len(A_B)), cant)
                for i in reac:
                    z = vertices.index(exoB[i])
                    for n in A_B:
                        if str(vertices[z].neighbors()[0]) == str(n) or str(vertices[z].neighbors()[1]) == str(n):
                            print("If 2.1.2.1")
                            if topology.particle_type_of_vertex(n) == "A":
                                print("If 2.1.2.1.1")
                                recipe.remove_edge(vertices.index(n), z)
                                recipe.remove_edge(vertices.index(n), coreB_index[0])
                                recipe.remove_edge(coreB_index[0], headB[0])
                                recipe.remove_edge(coreB_index[0], endoB_index[0])
                                recipe.change_particle_type(z, "exo")
                                recipe.change_particle_type(vertices.index(n), "celobiosa")
                                recipe.change_particle_type(coreB_index[0], "celobiosaX")
                                recipe.change_particle_type(headB[0], "glucosa")
                                recipe.change_particle_type(endoB_index[0], "endo")
                            elif topology.particle_type_of_vertex(n) == "B":
                                print("If 2.1.2.1.2")
                                recipe.remove_edge(vertices.index(n), z)
                                recipe.remove_edge(vertices.index(n), coreB_index[0])
                                recipe.remove_edge(coreB_index[0], headA[0])
                                recipe.remove_edge(coreB_index[0], endoB_index[0])
                                recipe.change_particle_type(z, "exo")
                                recipe.change_particle_type(vertices.index(n), "celobiosa")
                                recipe.change_particle_type(coreB_index[0], "celobiosaX")
                                recipe.change_particle_type(headA[0], "glucosa")
                                recipe.change_particle_type(endoB_index[0], "endo")
        elif len(A_B) == 2:
            print("If 2.2")
            if len(coreB_index) == 0:
                print("If 2.2.1")
                z = vertices.index(exoB[0])
                y = vertices.index(exoB[1])
                for n in A_B:
                    if str(vertices[z].neighbors()[0]) == str(n) or str(vertices[z].neighbors()[1]) == str(n):
                        print("If 2.2.1.1")
                        a = n
                        if topology.particle_type_of_vertex(a) == "A":
                            print("If 2.2.1.1.1")
                            for m in A_B:
                                if str(vertices[y].neighbors()[0]) == str(m) or str(vertices[y].neighbors()[1]) == str(m):
                                    print("If 2.2.1.1.1.1")
                                    b = m
                                    recipe.remove_edge(vertices.index(b), y)
                                    recipe.remove_edge(vertices.index(a), z)
                                    recipe.remove_edge(core[0], vertices.index(b))
                                    recipe.remove_edge(core[0], vertices.index(a))
                                    recipe.change_particle_type(z, "exo")
                                    recipe.change_particle_type(y, "exo")
                                    recipe.change_particle_type(vertices.index(a), "celobiosa")
                                    recipe.change_particle_type(core[0], "celobiosaX")
                                    recipe.change_particle_type(vertices.index(b), "glucosa")
                        elif topology.particle_type_of_vertex(a) == "B":
                            print("If 2.2.1.1.2")
                            for m in A_B:
                                if str(vertices[y].neighbors()[0]) == str(m) or str(vertices[y].neighbors()[1]) == str(m):
                                    print("If 2.2.1.1.2.1")
                                    b = m
                                    recipe.remove_edge(vertices.index(b), y)
                                    recipe.remove_edge(vertices.index(a), z)
                                    recipe.remove_edge(core[0], vertices.index(b))
                                    recipe.remove_edge(core[0], vertices.index(a))
                                    recipe.change_particle_type(z, "exo")
                                    recipe.change_particle_type(y, "exo")
                                    recipe.change_particle_type(vertices.index(a), "celobiosa")
                                    recipe.change_particle_type(core[0], "celobiosaX")
                                    recipe.change_particle_type(vertices.index(b), "glucosa")
            elif len(coreB_index) == 1:
                print("If 2.2.2")
                z = vertices.index(exoB[0])
                y = vertices.index(exoB[1])
                for n in A_B:
                    if str(vertices[z].neighbors()[0]) == str(n) or str(vertices[z].neighbors()[1]) == str(n):
                        print("If 2.2.2.1")
                        a = n
                        if topology.particle_type_of_vertex(a) == "A":
                            print("If 2.2.2.1.1")
                            for m in A_B:
                                if str(vertices[y].neighbors()[0]) == str(m) or str(vertices[y].neighbors()[1]) == str(m):
                                    print("If 2.2.2.1.1.1")
                                    b = m
                                    recipe.remove_edge(vertices.index(a), z)
                                    recipe.remove_edge(vertices.index(b), y)
                                    recipe.remove_edge(coreB_index[0], vertices.index(a))
                                    recipe.remove_edge(coreB_index[0], vertices.index(b))
                                    recipe.change_particle_type(z, "exo")
                                    recipe.change_particle_type(y, "exo")
                                    recipe.change_particle_type(vertices.index(a), "celobiosa")
                                    recipe.change_particle_type(vertices.index(b), "celobiosaX")
                                    recipe.change_particle_type(coreB_index[0], "glucosa")
                                    recipe.change_particle_type(endoB_index[0], "endo")
                        elif topology.particle_type_of_vertex(a) == "B":
                            print("If 2.2.2.1.2")
                            for m in A_B:
                                if str(vertices[y].neighbors()[0]) == str(m) or str(vertices[y].neighbors()[1]) == str(m):
                                    print("If 2.2.2.1.2.1")
                                    b = m
                                    recipe.remove_edge(vertices.index(a), z)
                                    recipe.remove_edge(vertices.index(b), y)
                                    recipe.remove_edge(coreB_index[0], vertices.index(a))
                                    recipe.remove_edge(coreB_index[0], vertices.index(b))
                                    recipe.change_particle_type(z, "exo")
                                    recipe.change_particle_type(y, "exo")
                                    recipe.change_particle_type(vertices.index(a), "celobiosa")
                                    recipe.change_particle_type(vertices.index(b), "celobiosaX")
                                    recipe.change_particle_type(coreB_index[0], "glucosa")
                                    recipe.change_particle_type(endoB_index[0], "endo")
    
    if  len(core_coreB) > 2:
        print("If 3")
        if len(coreB_index) == 0:
            print("If 3.1")
            cant = 1
            reac = random.sample(range(0, len(A_B)), cant)
            for i in reac:
                z = vertices.index(exoB[i])
                for n in A_B:
                    if str(vertices[z].neighbors()[0]) == str(n) or str(vertices[z].neighbors()[1]) == str(n):
                        print("If 3.1.1")
                        if topology.particle_type_of_vertex(n) == "A":
                            print("If 3.1.1.1")
                            condA = core_coreB[0] in coreB_index or core_coreB[1] in coreB_index
                            if not condA:
                                print("If 3.1.1.1.1")
                                recipe.remove_edge(vertices.index(n), z)
                                recipe.remove_edge(vertices.index(n), core[0])
                                recipe.remove_edge(core[0], core[1])
                                recipe.change_particle_type(z, "exo")
                                recipe.change_particle_type(vertices.index(n), "celobiosa")
                                recipe.change_particle_type(core[0], "celobiosaX")
                                recipe.change_particle_type(core[1], "headA")
                            else:
                                print("Atasco 2")
                        elif topology.particle_type_of_vertex(n) == "B":
                            print("If 3.1.1.2")
                            condB = core_coreB[-1] in coreB_index or core_coreB[-2] in coreB_index
                            if not condB:
                                print("If 3.1.1.2.1")
                                recipe.remove_edge(vertices.index(n), z)
                                recipe.remove_edge(vertices.index(n), core[-1])
                                recipe.remove_edge(core[-1], core[-2])
                                recipe.change_particle_type(z, "exo")
                                recipe.change_particle_type(vertices.index(n), "celobiosa")
                                recipe.change_particle_type(core[-1], "celobiosaX")
                                recipe.change_particle_type(core[-2], "headB")
                            else:
                                print("Atasco 3")


def exog1_reaction_function(topology):
    recipe = readdy.StructuralReactionRecipe(topology)
    classified_particles = classify_particles(topology)

    if should_change_topology_type(classified_particles):
        recipe.change_topology_type("TopologyB")
    if len(classified_particles["exoB"]) > 0:
        print("Entro a reaccion")
        process_reactions(topology.get_graph().get_vertices(), topology, recipe, classified_particles)
        
    return recipe


def process_exoB_reactions2(recipe, vertices, exoB, A_B, topology):
    if len(exoB) > 0:
        cant = 1  # Number of reactions to process
        reac = random.sample(range(len(A_B)), cant)  # Randomly select indices from A_B
        
        for i in reac:
            z = vertices.index(exoB[i])  # Find the index of exoB particle in vertices
            
            for n in A_B:
                if str(vertices[z].neighbors()[0]) == str(n) or str(vertices[z].neighbors()[1]) == str(n):
                    if topology.particle_type_of_vertex(n) == "A":
                        recipe.remove_edge(n, exoB[i])
                        recipe.change_particle_type(n, "headA")
                        recipe.change_particle_type(exoB[i], "exo")
                    elif topology.particle_type_of_vertex(n) == "B":
                        recipe.remove_edge(n, exoB[i])
                        recipe.change_particle_type(n, "headB")
                        recipe.change_particle_type(exoB[i], "exo")
                    
    return recipe

def exog2_rate_function(topology):  # k-1 disociacion exoglucanasa
	return 400


def exog2_reaction_function(topology):
    recipe = readdy.StructuralReactionRecipe(topology)
    classified_particles = classify_particles(topology)
    
    exoB = classified_particles["exoB"]
    A_B = classified_particles["A_B"]
    
    if should_change_topology_type(classified_particles):
        recipe.change_topology_type("TopologyB")
        
    if len(exoB) > 0:
        process_exoB_reactions2(recipe, topology.get_graph().get_vertices(), exoB, A_B, topology)    
        
    return recipe



