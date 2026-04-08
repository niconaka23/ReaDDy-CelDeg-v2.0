#%% 
# Load Libraries
import readdy
#%% 

## remove leftover cellulose ##

def decayrestos_rate_function(topology):
	return 400.
def decayrestos_reaction_function(topology):
	recipe = readdy.StructuralReactionRecipe(topology)
	vertices = topology.get_graph().get_vertices()
	edges = topology.get_graph().get_edges()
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

