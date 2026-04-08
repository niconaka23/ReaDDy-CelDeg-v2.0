#%%
# Load Libraries
import readdy
import numpy as np
import csv
import os
from datetime import datetime
import shutil
#%%

def trajectory(particle_radio, output_file):
    traj = readdy.Trajectory(output_file)
    traj.convert_to_xyz(particle_radii=particle_radio)
    time, counts = traj.read_observable_number_of_particles()
    times, positions = traj.read_observable_particle_positions()
    times = [t * 1e-2 for t in times]  # Multiply directly without converting to numpy array
    return counts, times, positions

def squared(positions, box_size = 48.0):
    T = len(positions)
    N = len(positions[0])
    pos = np.zeros(shape=(T, N, 3))
    for t in range(T):
        for n in range(N):
            pos[t, n, 0] = positions[t][n][0]
            pos[t, n, 1] = positions[t][n][1]
            pos[t, n, 2] = positions[t][n][2]
    box_indices = np.zeros(shape=(T, N, 3), dtype=int)
    for t in range(1, T):
        for n in range(N):
            for coord in [0, 1, 2]:
                delta = pos[t, n, coord] - pos[t-1, n, coord]
                if delta > 0.5 * box_size:
                    box_indices[t, n, coord] = box_indices[t-1, n, coord] - 1
                elif delta < - 0.5 * box_size:
                    box_indices[t, n, coord] = box_indices[t-1, n, coord] + 1
                else:
                    box_indices[t, n, coord] = box_indices[t-1, n, coord]
    wrapped_pos = np.zeros_like(pos)
    for t in range(T):
        for n in range(N):
            wrapped_pos[t, n] = pos[t, n] + box_indices[t, n].astype(float) * box_size
    
    difference = wrapped_pos - wrapped_pos[0]
    squared_displacements = np.sum(difference * difference, axis=2)  # sum over coordinates, per particle per timestep
    squared_displacements = squared_displacements.transpose()
    return squared_displacements


def average_across_first_axis(values):
	n_values = len(values)
	mean = np.sum(values, axis=0) / n_values
	difference = values - mean  # broadcasting starts with last axis
	std_dev = np.sqrt(np.sum(difference * difference, axis=0) / n_values)
	std_err = np.sqrt(np.sum(difference * difference, axis=0) / n_values ** 2)
	return mean, std_dev, std_err

def msd(times, positions, msd_file):
    mean, std_dev, std_err = average_across_first_axis(squared(positions))
    tim = list(times)
    men = list(mean)
    rows = zip(tim, men)

    with open(msd_file, "w") as f:
        writer = csv.writer(f)
        writer.writerow(["time","msd"])
        for row in rows:
            writer.writerow(row)
    return


def export_particles(counts, time):
    celobiose = [item[0] for item in counts]
    celobioseB = [item[1] for item in counts]
    celobioseI = [item[2] for item in counts]
    glucose = [item[3] for item in counts]
    headB = [item[4] for item in counts]
    B = [item[5] for item in counts]
    reducingsugars = [int(item[0]) + int(item[1]) + int(item[2]) + int(item[3]) + int(item[4]) +   int(item[5]) for item in counts] 
    totalcelobiose = [int(item[0]) + int(item[1]) + int(item[2]) for item in counts]
    endoB = [item[6] for item in counts]
    time = list(time)
    celobiose = list(celobiose)
    celobioseB = list(celobioseB)
    celobioseI = list(celobioseI)
    glucose = list(glucose)
    headB = list(headB)
    B_B = list(B)
    reducingsugars = list(reducingsugars)
    totalcelobiose = list(totalcelobiose)
    endoB = list(endoB)
    rows = zip(time, celobiose, celobioseB, celobioseI, glucose, headB, B_B, reducingsugars, totalcelobiose, endoB)
    return rows

def post_processing(particle_radii, output_file, msd_file, counts_file):
    counts, times, positions = trajectory(particle_radii, output_file)
    msd(times, positions, msd_file)
    time = list(times)
    rows = export_particles(counts, time)
    with open(counts_file, 'w') as f:
    	wr = csv.writer(f)
    	wr.writerow(("time", "cellobiose", "cellobioseB", "cellobioseI", "glucose", "headB", "B", "AzucaresReductores", "celobiosatotal", "endoB"))
    	for row in rows:
    		wr.writerow(row)
    return

def create_experiment_directory(output_dir):
    current_datetime = datetime.now().strftime("%Y-%m-%d_%H-%M")
    new_experiment_name = f"{current_datetime}"
    new_dir_path = os.path.join(output_dir, new_experiment_name)
    os.makedirs(new_dir_path, exist_ok=True)
    return new_dir_path

def save_scripts(script_filenames, target_directory):
    # Ensure the target directory exists
    if not os.path.exists(target_directory):
        os.makedirs(target_directory)
    
    for script in script_filenames:
        # Copy each script to the target directory
        try:
            shutil.copy2(script, target_directory)
        except FileNotFoundError:
            print(f"File {script} not found.")
    return 

