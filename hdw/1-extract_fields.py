import os
import subprocess
from get_data import * 
from datetime import datetime

os.chdir("/home/chikhi/SAVE/repositories/NWP-Algerie/HDW")

# Reading the date from a file named 'date' in the current directory
AA, MM, DD, RES, AA_next, MM_next, DD_next, AA_nn ,MM_nn,DD_nn = read_date()
config = load_config()

# Define directories relatively
bin_path = 'bin/edf'
namel_dir = 'templates/edf'
fp_dir = f'fp/{AA}{MM}{DD}'
fp_name = f'FULLPOS_{AA}{MM}{DD}{RES}_00'
out_ascii = f'output/{AA}{MM}{DD}'

# Create output directory if it doesn't exist
os.makedirs(out_ascii, exist_ok=True)

# Loop over parameters and time intervals
for par in ['clst', 'clsu', 'clsv', 'clsh']:
    for echeance in range(config['ech_ranges'][0], config['ech_ranges'][1] + 1, config['ech_ranges'][2]):
        echeance_str = f'{echeance:02}'
        input_path = f'{fp_dir}/{fp_name}{echeance_str}'
        output_path = f'{out_ascii}/{par}_{echeance_str}'
        cmd = f'{bin_path} {namel_dir}/namel_{par} {input_path}'
        print(cmd)
        # Execute the external command
        subprocess.run(cmd, shell=True)
        # Move the ASCII file to the output directory
        os.rename(f'ASCII.{fp_name}{echeance_str}', output_path)
        # Clean up INFO files
        for f in os.listdir('.'):
            if f.startswith('INFO'):
                os.remove(f)
print('\n \n')
print('*********************')
print('RUN 2-plot_hdw.py')
run_next_program('2-plot_hdw.py')
print('********************')
