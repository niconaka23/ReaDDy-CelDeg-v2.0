#%% 
# Load Libraries
import readdy
import random

#%% 
# Adding reactions 

## Endo


def endog1_rate_function(topology): 		#kcat para reaccion de endoglucanasa
	return 400.	#400

def classify_particles(topology):
    """Classify particles by type and store their indices in appropriate lists."""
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
        'A_B': [],
        'coreB_endoB': {'endoB': [], 'coreB': []}
    }

    for i, v in enumerate(vertices):
        particle_type = topology.particle_type_of_vertex(v)

        if particle_type in classified_particles:
            classified_particles[particle_type].append(i)
            
            if particle_type in ['core', 'coreB']:
                classified_particles['core_coreB'].append(i)
            
            if particle_type == 'coreB':
                classified_particles['coreB_index'].append(i)
                classified_particles['coreB_endoB']['coreB'].append(v)
                
            if particle_type == 'endoB':
                classified_particles['coreB_endoB']['endoB'].append(v)
                
    return classified_particles


def should_change_topology_type(classified_particles):
    """Check if the topology type should be changed to 'TopologyB'."""
    return all(len(classified_particles[key]) == 0 for key in ['endoB', 'endo', 'exo', 'exoB', 'cbm', 'cbmB'])


def process_reaction(recipe, n, endo_particle, vertices, coreB_pos, coreB_side, core_coreB):
    """Handles particle reactions and changes based on `lado` (side)."""
    if coreB_side == 1:
        recipe.remove_edge(n, endo_particle)
        recipe.remove_edge(vertices.index(n), core_coreB[coreB_pos+1])
        recipe.change_particle_type(core_coreB[coreB_pos+1], "headA")
        recipe.change_particle_type(n, "headB")
    else:
        recipe.remove_edge(n, endo_particle)
        recipe.remove_edge(vertices.index(n), core_coreB[coreB_pos-1])
        recipe.change_particle_type(core_coreB[coreB_pos-1], "headB")
        recipe.change_particle_type(n, "headA")
    recipe.change_particle_type(endo_particle, "endo")


def handle_no_reaction(recipe, n, endo_particle):
    """Handles the no-reaction scenario."""
    recipe.remove_edge(n, endo_particle)
    recipe.change_particle_type(n, "core")
    recipe.change_particle_type(endo_particle, "endo")


def check_reaction_conditions(vertices, z, n, coreB_position, core_coreB, coreB_index):
    """Checks the reaction conditions for coreB."""
    cond2 = True
    cond1 = 1 <= coreB_position <= len(core_coreB) - 2
    if cond1 == True:
        cond2 = (
           core_coreB[coreB_position + 1] in coreB_index or
           core_coreB[coreB_position - 1] in coreB_index
        )
    return cond1, cond2


def process_endoB_reactions(recipe, vertices, coreB_endoB, core_coreB, coreB_index):
    """Processes reactions between coreB and endoB particles."""
    if len(coreB_endoB['endoB']) > 0:
        for i, endo_particle in enumerate(coreB_endoB['endoB']):
            lado = random.randint(0, 1)
            z = vertices.index(endo_particle)
            probability_test = random.randrange(1, 1000)
            print(probability_test)
            if probability_test <= 3:
                for n in coreB_endoB['coreB']:
                    neighbors = vertices[z].neighbors()


                    if str(neighbors[0]) == str(n) or str(neighbors[-1]) == str(n):
                        coreB_position = core_coreB.index(vertices.index(n))
                        cond1, cond2 = check_reaction_conditions(vertices, z, n, coreB_position, core_coreB, coreB_index)

                        if cond1 and not cond2:
                            process_reaction(recipe, n, endo_particle, vertices, coreB_position, lado, core_coreB)
                        else:
                            handle_no_reaction(recipe, n, endo_particle)
                    else:
                        handle_no_reaction(recipe, n, endo_particle)
    return recipe



def endog1_reaction_function(topology):
    recipe = readdy.StructuralReactionRecipe(topology)
    classified_particles = classify_particles(topology)
    
    if should_change_topology_type(classified_particles):
        recipe.change_topology_type("TopologyB")

    if len(classified_particles['endoB']) > 0:
        process_endoB_reactions(recipe, topology.get_graph().get_vertices(), 
                                classified_particles['coreB_endoB'],
                                classified_particles['core_coreB'], 
                                classified_particles['coreB_index'])

    return recipe

def endog2_rate_function(topology): 		#kcat para reaccion de endoglucanasa
	return 400.	#400

def apply_reactions_2(recipe, vertices, classified_particles):
    coreB_endoB = classified_particles['coreB_endoB'] 
    for i, v in enumerate(coreB_endoB.get('endoB', [])):
        probability_test = random.randrange(1, 1000)
        z = vertices.index(coreB_endoB['endoB'][i])
        if probability_test <= 1:
            for n in coreB_endoB["coreB"]:
                if str(vertices[z].neighbors()[0]) == str(n) or str(vertices[z].neighbors()[-1]) == str(n) :					
                    recipe.remove_edge(n, coreB_endoB["endoB"][i])		#corte enlace entre indice coreB y indice endoB (separa enzima)
                    recipe.change_particle_type(n, "core")			#conversion particula indice coreB en extremo headB
                    recipe.change_particle_type(coreB_endoB["endoB"][i], "endo")			#conversion particula indice endoB en endo (regeneracion enzima)
    return

def endog2_reaction_function(topology):
    recipe = readdy.StructuralReactionRecipe(topology)
    classified_particles = classify_particles(topology)
    
    if should_change_topology_type(classified_particles):
        recipe.change_topology_type("TopologyB")
    if len(classified_particles['endoB']) > 0:
        apply_reactions_2(recipe, topology.get_graph().get_vertices(), classified_particles)
    return recipe



## remove leftover cellulose ##

def decayrestos_rate_function(topology):
	return 400.
def decayrestos_reaction_function(topology):
	recipe = readdy.StructuralReactionRecipe(topology)
	vertices = topology.get_graph().get_vertices()
	edges = topology.get_graph().get_edges()
	nvertices = len(vertices)
	lista_core = [] 		#lista con index de core en orden
	lista_coreB = []		#lista con index de coreB en orden
	lista_endoB = []		#lista con index de endoB en orden
	lista_coreB_endoB = {}		#diccionario con keys = nombre de particula, values = listas con index de particulas en orden
	lista_headB = []		#lista con index de headB en orden
	for v in vertices:
		b = topology.particle_type_of_vertex(v)
		#print(a,b)
		if len(vertices) == 1 and b =='headA':
			#print ("restos")
			recipe.change_particle_type(v, "glucosa")
		if len(vertices) == 1 and b =='headB':
			#print ("restos")
			recipe.change_particle_type(v, "glucosa")
	for e in edges:
		v1_ref, v2_ref = e[0], e[1]
		v1 = v1_ref.get()
		v2 = v2_ref.get()
		a = [topology.particle_type_of_vertex(v1), topology.particle_type_of_vertex(v2)]
		b = [v1.particle_index, v2.particle_index]
		if len(vertices) == 2:
			if a[0]=='headA' and a[1]=='headA':
				#print ("restos")
				recipe.separate_vertex(0)
				recipe.change_particle_type(0, "celobiosa")
				recipe.change_particle_type(1, "celobiosaX")
			elif a[0]=='headA' and a[1]=='headB':
				#print ("restos")
				recipe.separate_vertex(0)
				recipe.change_particle_type(0, "celobiosa")
				recipe.change_particle_type(1, "celobiosaX")
			elif a[0]=='headB' and a[1]=='headA':
				#print ("restos")
				recipe.separate_vertex(0)
				recipe.change_particle_type(0, "celobiosa")
				recipe.change_particle_type(1, "celobiosaX")
			elif a[0]=='headB' and a[1]=='headB':
				#print ("restos")
				recipe.separate_vertex(0)
				recipe.change_particle_type(0, "celobiosa")
				recipe.change_particle_type(1, "celobiosaX")
	return recipe
