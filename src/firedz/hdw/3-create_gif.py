import imageio.v2  as imageio
import os
from get_data import * 
from datetime import datetime

os.chdir("/home/chikhi/SAVE/repositories/NWP-Algerie/HDW")

# Read date

AA, MM, DD, RES, AA_next, MM_next, DD_next, AA_nn ,MM_nn,DD_nn = read_date()

config = load_config()


out_maps = f'maps/{AA}{MM}{DD}'


def create_gif(input_folder, output_file, duration):
    images = []
    # Ensure files are sorted by time to maintain chronological order in the GIF
    file_names = sorted([fn for fn in os.listdir(input_folder) if fn.endswith('.png')])
    for file_name in file_names:
        file_path = os.path.join(input_folder, file_name)
        images.append(imageio.imread(file_path))
    # Save the images as a GIF with each frame shown for 'duration' seconds
    imageio.mimsave(output_file, images,fps=duration, loop = 0)


# Set the directory containing your PNG files
input_folder = f'maps/{AA}{MM}{DD}'  # Replace YYYYMMDD with the actual date directory
output_file = f'maps/{AA}{MM}{DD}/HDW_index_{AA}{MM}{DD}.gif'
duration = 0.8 # Duration each frame appears (in seconds)

create_gif(input_folder, output_file, duration)


run_next_program('4-send_MSG.py')

print("\n *********************** ") 
print("MAPS generated successfully ")
print(f"check here : {out_maps}") 