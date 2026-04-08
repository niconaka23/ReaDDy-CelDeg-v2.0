#%%
# Load Libraries
import numpy as np
import random

#%%
# Substrates #

def add_crystalline_cellulose(simulation, num_layers=5):
    """
    Adds crystalline cellulose to the simulation.

    Parameters:
        simulation: The simulation object to which the cellulose is added.
        num_layers: The number of layers of cellulose to add. Default is 5.
    """
    for x in range(num_layers):
        for z in range(num_layers):
            # Position of each strand in the cellulose block
            posiciones = np.array([
                [-15.0, -2.5 + x, 0.0 + z],
                [-14.0, -2.5 + x, 0.0 + z],
                [-13.0, -2.5 + x, 0.0 + z],
                [-12.0, -2.5 + x, 0.0 + z],
                [-11.0, -2.5 + x, 0.0 + z],
                [-10.0, -2.5 + x, 0.0 + z],
                [-9.0, -2.5 + x, 0.0 + z],
                [-8.0, -2.5 + x, 0.0 + z],
                [-7.0, -2.5 + x, 0.0 + z],
                [-6.0, -2.5 + x, 0.0 + z],
                [-5.0, -2.5 + x, 0.0 + z],
                [-4.0, -2.5 + x, 0.0 + z],
                [-3.0, -2.5 + x, 0.0 + z],
                [-2.0, -2.5 + x, 0.0 + z],
                [-1.0, -2.5 + x, 0.0 + z],
                [0.0, -2.5 + x, 0.0 + z],
                [1.0, -2.5 + x, 0.0 + z],
                [2.0, -2.5 + x, 0.0 + z],
                [3.0, -2.5 + x, 0.0 + z],
                [4.0, -2.5 + x, 0.0 + z],
                [5.0, -2.5 + x, 0.0 + z],
                [6.0, -2.5 + x, 0.0 + z],
                [7.0, -2.5 + x, 0.0 + z],
                [8.0, -2.5 + x, 0.0 + z],
                [9.0, -2.5 + x, 0.0 + z],
                [10.0, -2.5 + x, 0.0 + z],
                [11.0, -2.5 + x, 0.0 + z],
                [12.0, -2.5 + x, 0.0 + z],
                [13.0, -2.5 + x, 0.0 + z],
                [14.0, -2.5 + x, 0.0 + z]
            ])

            # Add cellulose topology
            celulosa = simulation.add_topology(
                "TopologyB",
                ["headA", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "headB"],
                posiciones
            )

            # Configure the graph connectivity
            graph = celulosa.get_graph()
            for node in range(29):
                graph.add_edge(node, node + 1)
    return



def add_celobiose(simulation, n):
    count = 0 
    
    while count in range(0, n, 1):
    	
    	x = random.randint(-60, 60)
    	y = random.randint(-60, 60)
    	z = random.randint(-60, 60)
    		
    	count += 1
    	posiciones = [[0. + x, 0. + y, 0. + z]]
    	BLS = simulation.add_topology(topology_type="TopologyC", particle_types=["celobiosa"], positions = np.array(posiciones))
    	#graph = BLS.get_graph()
    	#graph.add_edge(0, 1)
    return 



def add_cmc(simulation, n):
    
    for i in range(0, n, 1):
    	
    	x = random.randint(-30, 30)
    	y = random.randint(-30, 30)
    	z = random.randint(-30, 30)
    
    #posición del graph de cada hebra del bloque de celulosa
    	posiciones = np.array([
    		[x + 0. ,0. + y,0. + z],
    		[x + 1. ,0.  + y ,0. + z],
    		[x + 2. ,0. + y,0. + z],
    		[x + 3. ,0. + y,0. + z],
    		[x + 4. ,0. + y,0. + z],
    		[x + 5. ,0. + y,0. + z],
    		[x + 6. ,0. + y,0. + z],
    		[x + 7. ,0. + y,0. + z],
    		[x + 8. ,0. + y,0. + z],
    		[x + 9. ,0. + y,0. + z],
    		[x + 10. ,0. + y,0. + z],	
    		[x + 11. ,0. + y,0. + z],
    		[x + 12. ,0. + y,0. + z],
    		[x + 13. ,0. + y,0. + z],
    		[x + 14. ,0. + y,0. + z],
    		[x + 15. ,0. + y,0. + z],
    		[x + 16. ,0. + y,0. + z],
    		[x + 17. ,0. + y,0. + z],
    		[x + 18. ,0. + y,0. + z],
    		[x + 19. ,0. + y,0. + z],
    		[x + 20. ,0. + y,0. + z],
    		[x + 21. ,0. + y,0. + z],
    		[x + 22. ,0. + y,0. + z],
    		[x + 23. ,0. + y,0. + z],
    		[x + 24. ,0. + y,0. + z],
    		[x + 25. ,0. + y,0. + z],
    		[x + 26. ,0. + y,0. + z],
    		[x + 27. ,0. + y,0. + z],
    		[x + 28. ,0. + y,0. + z],
    		[x + 29. ,0. + y,0. + z],
    		[x + 30. ,0. + y,0. + z],
    		[x + 31. ,0. + y,0. + z],
    		[x + 32. ,0. + y,0. + z],
    		[x + 33. ,0. + y,0. + z],
    		[x + 34. ,0. + y,0. + z],
    		[x + 35. ,0. + y,0. + z],
    		[x + 36. ,0. + y,0. + z],
    		[x + 37. ,0. + y,0. + z],
    		[x + 38. ,0. + y,0. + z],
    		[x + 39. ,0. + y,0. + z]])
    		   
    #conformacion del graph de celulosa
    	celulosa = simulation.add_topology("TopologyB", ["headA", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core", "core","core", "core", "core", "core", "core", "core", "core", "core", "core", "core","core", "core", "core", "core", "core", "core", "core", "core", "core", "headB"], posiciones)	
    
    #Conectividad del graph
    	#graph = BLS.get_graph()
    	celulosa.get_graph().add_edge(0, 1)
    	celulosa.get_graph().add_edge(1, 2)
    	celulosa.get_graph().add_edge(2, 3)
    	celulosa.get_graph().add_edge(3, 4)
    	celulosa.get_graph().add_edge(4, 5)
    	celulosa.get_graph().add_edge(5, 6)
    	celulosa.get_graph().add_edge(6, 7)
    	celulosa.get_graph().add_edge(7, 8)
    	celulosa.get_graph().add_edge(8, 9)
    	celulosa.get_graph().add_edge(9, 10)
    	celulosa.get_graph().add_edge(10, 11)
    	celulosa.get_graph().add_edge(11, 12)
    	celulosa.get_graph().add_edge(12, 13)
    	celulosa.get_graph().add_edge(13, 14)
    	celulosa.get_graph().add_edge(14, 15)
    	celulosa.get_graph().add_edge(15, 16)
    	celulosa.get_graph().add_edge(16, 17)
    	celulosa.get_graph().add_edge(17, 18)
    	celulosa.get_graph().add_edge(18, 19)
    	celulosa.get_graph().add_edge(19, 20)
    	celulosa.get_graph().add_edge(20, 21)
    	celulosa.get_graph().add_edge(21, 22)
    	celulosa.get_graph().add_edge(22, 23)
    	celulosa.get_graph().add_edge(23, 24)
    	celulosa.get_graph().add_edge(24, 25)
    	celulosa.get_graph().add_edge(25, 26)
    	celulosa.get_graph().add_edge(26, 27)
    	celulosa.get_graph().add_edge(27, 28)
    	celulosa.get_graph().add_edge(28, 29)
    	celulosa.get_graph().add_edge(29, 30)
    	celulosa.get_graph().add_edge(30, 31)
    	celulosa.get_graph().add_edge(31, 32)
    	celulosa.get_graph().add_edge(32, 33)
    	celulosa.get_graph().add_edge(33, 34)
    	celulosa.get_graph().add_edge(34, 35)
    	celulosa.get_graph().add_edge(35, 36)
    	celulosa.get_graph().add_edge(36, 37)
    	celulosa.get_graph().add_edge(37, 38)
    	celulosa.get_graph().add_edge(38, 39)
    return

#%%
# Enzimes #

def add_random_BLS(simulation, N, BLScgs_particle_graph, Fs_particle_graph, ENZYME_ARRAY):
    """
    Adds random BLS topologies to the simulation.
    """
    count = 0 
    
    while count in range(0, N, 1):
        
        x = random.randint(-30, 30)
        y = random.randint(-30, 30)
        z = random.randint(-30, 30)
    
        if int(x) in range(-20, 20) and int(y) in range(-20, -6) and int(z) in range(-5, 9):
            count = count
        elif int(x) in range(-20, 20) and int(y) in range(10, 24) and int(z) in range(-5,9):
        		count = count   
        else:
            
            posiciones = [[0. + x, 0. + y, 0. + z]]
            
            scaffold = simulation.add_topology(topology_type="TopologyA", particle_types=str(BLScgs_particle_graph[count]), positions = np.array(posiciones))
            
            graph = scaffold.get_graph()
            	    	
            posiciones1 = [[3.5 + x, 0. + y, 0 + z], [6. + x, 0. + y, 0. + z]]
            enz1 = simulation.add_topology(topology_type="TopologyC", particle_types=[str(Fs_particle_graph[count]), ENZYME_ARRAY[0]], positions = np.array(posiciones1))	#1

            graph = enz1.get_graph()
            graph.add_edge(0, 1)

#
            posiciones2 = [[0. + x, 3.5 + y, 0. + z], [0. + x, 6. + y, 0. + z]]

            enz2 = simulation.add_topology(topology_type="TopologyC", particle_types=[str(Fs_particle_graph[count]), ENZYME_ARRAY[1]], positions = np.array(posiciones2))	#2
            
            graph = enz2.get_graph()
            graph.add_edge(0, 1)
            
            #
            posiciones3 = [[0 + x, 0. + y, 3.5 + z], [0. + x, 0. + y, 6. + z]]
            
            enz3 = simulation.add_topology(topology_type="TopologyC", particle_types=[str(Fs_particle_graph[count]), ENZYME_ARRAY[2]], positions = np.array(posiciones3))	#3
            	
            graph = enz3.get_graph()
            graph.add_edge(0, 1)
            
            
            posiciones4 = [[-3.5 + x, 0. + y, 0 + z], [-6. + x, 0. + y, 0. + z]]
            
            enz4 = simulation.add_topology(topology_type="TopologyC", particle_types=[str(Fs_particle_graph[count]), ENZYME_ARRAY[3]], positions = np.array(posiciones4))	#4
            
            graph = enz4.get_graph()
            graph.add_edge(0, 1)
            
            #
            posiciones5 = [[0. + x, -3.5 + y, 0. + z], [0. + x, -6. + y, 0. + z]]
            
            enz5 = simulation.add_topology(topology_type="TopologyC", particle_types=[str(Fs_particle_graph[count]), ENZYME_ARRAY[4]], positions = np.array(posiciones5))	#5
            
            graph = enz5.get_graph()
            graph.add_edge(0, 1)
            
            #
            posiciones6 = [[0 + x, 0. + y, -3.5 + z], [0. + x, 0. + y, -6. + z]]
            
            enz6 = simulation.add_topology(topology_type="TopologyC", particle_types=[str(Fs_particle_graph[count]), ENZYME_ARRAY[5]], positions = np.array(posiciones6))	#3
            
            graph = enz6.get_graph()
            graph.add_edge(0, 1)
            
            
            posiciones7 = [[3.5 + x, 3.5 + y, 0 + z], [6. + x, 6. + y, 0. + z]]
            
            enz7 = simulation.add_topology(topology_type="TopologyC", particle_types=[str(Fs_particle_graph[count]), ENZYME_ARRAY[6]], positions = np.array(posiciones7))	#1
            
            graph = enz7.get_graph()
            graph.add_edge(0, 1)
            
            #
            posiciones8 = [[3.5 + x, 0 + y, 3.5 + z], [6. + x, 0. + y,6. + z]]
            
            enz8 = simulation.add_topology(topology_type="TopologyC", particle_types=[str(Fs_particle_graph[count]), ENZYME_ARRAY[7]], positions = np.array(posiciones8))	#2
            
            graph = enz8.get_graph()
            graph.add_edge(0, 1)
            
            #
            posiciones9 = [[0 + x, -3.5 + y, -3.5 + z], [0. + x, -6. + y, -6. + z]]
            
            enz9 = simulation.add_topology(topology_type="TopologyC", particle_types=[str(Fs_particle_graph[count]), ENZYME_ARRAY[8]], positions = np.array(posiciones9))	#3
            
            graph = enz9.get_graph()
            graph.add_edge(0, 1)
            
            #
            posiciones10 = [[-3.5 + x, 0. + y, -3.5 + z], [-6. + x, 0. + y, -6. + z]]
            
            enz10 = simulation.add_topology(topology_type="TopologyC", particle_types=[str(Fs_particle_graph[count]), ENZYME_ARRAY[9]], positions = np.array(posiciones10))	#3
            
            graph = enz10.get_graph()
            graph.add_edge(0, 1)
                        
            
            count += 1

    return 

def add_enzyme_linker(simulation, enzyme_type, n):
    count = 0 
    half_n = n // 2
    
    while count in range(0, n, 1):
    	
        x = random.randint(-30, 30)
        y = random.uniform(-30, 30)
        z = random.uniform(-30, 30)
        
        if int(x) in np.arange(-0.5, 0.5) and int(y) in np.arange(-0.5, -0.45) and int(z) in np.arange(0, 0.05):
            count = count
        else:
            count += 1
            if enzyme_type == 'endo_exo':
                if count <= half_n:
                    current_enzyme_type = 'endo'
                else:
                    current_enzyme_type = 'exo'
            else:
                current_enzyme_type = enzyme_type
            posiciones = [[0. + x, 0. + y, 0. + z], [0.0325 + x, 0. + y, 0. + z]]
            BLS = simulation.add_topology(topology_type="TopologyC", particle_types=["F1", str(current_enzyme_type)], positions = np.array(posiciones))
            graph = BLS.get_graph()
            graph.add_edge(0, 1)
    return 

def add_enzyme(simulation, enzyme_type, n):
    count = 0
    half_n = n // 2
    while count in range(0, n, 1):
        x = random.uniform(-30, 30)
        y = random.uniform(-30, 30)
        z = random.uniform(-30, 30)
        if int(x) in np.arange(-17, 17) and int(y) in np.arange(-5, 5) and int(z) in np.arange(-2, 7):
            count = count
        else:
            count += 1
            if enzyme_type == 'endo_exo':
                if count <= half_n:
                    current_enzyme_type = 'endo'
                else:
                    current_enzyme_type = 'exo'
            else:
                current_enzyme_type = enzyme_type
            
            posiciones = [[0. + x, 0. + y, 0. + z]]
            BLS = simulation.add_topology(topology_type="TopologyC", particle_types=[str(current_enzyme_type)], positions = np.array(posiciones))
            graph = BLS.get_graph()
            graph.add_edge(0, 1)
    return 

def add_random_enzyme(simulation, N, TYPE, BLScgs_particle_graph, Fs_particle_graph, ENZYME_ARRAY, ENZYME_TYPE):
    if TYPE == 'BLS':
        add_random_BLS(simulation, N, BLScgs_particle_graph, Fs_particle_graph, ENZYME_ARRAY)
    elif TYPE == 'FREE':
        add_enzyme_linker(simulation, ENZYME_TYPE, N) #TODO
    return


#%%

def add_structures(simulation, enzyme_type,):
    add_crystalline_cellulose(simulation)
    
    return
