import json
import paramiko
import os
import subprocess
from datetime import datetime, timedelta

os.chdir("/home/chikhi/SAVE/repositories/NWP-Algerie/HDW")


def load_config():
    try:
        with open('.config.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Configuration file not found. Make sure '.config.json' exists.")
        exit(1)

from datetime import datetime

def read_date():
    # Always read the current date
    today = datetime.now()
    next_day = today + timedelta(days=1)
    nnday= next_day + timedelta(days=1)
    AA = today.strftime('%Y')   # Year as 'AAAA'
    MM = today.strftime('%m')   # Month as 'MM'
    DD = today.strftime('%d')   # Day as 'DD'
    RES = '00'
    AA_next = next_day.strftime('%Y')   # Year as 'AAAA'
    MM_next = next_day.strftime('%m')   # Month as 'MM'
    DD_next = next_day.strftime('%d')   # Day as 'DD'
    
    AA_nn = nnday.strftime('%Y')   # Year as 'AAAA'
    MM_nn = nnday.strftime('%m')   # Month as 'MM'
    DD_nn = nnday.strftime('%d')   # Day as 'DD'
    return AA, MM, DD, RES, AA_next, MM_next, DD_next, AA_nn ,MM_nn,DD_nn

def create_sftp_client(host, port, username, password):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(host, port, username, password)
    except Exception as e:
        print(f"Failed to connect to {host}. Error: {e}")
        exit(1)
    return client.open_sftp()

def fetch_files(config, AA, MM, DD, RES):
    sftp = create_sftp_client(config['host'], 22, config['username'], config['password'])
    try:
        for ech in range(config['ech_ranges'][0], config['ech_ranges'][1] + 1, config['ech_ranges'][2]):
            ech_formatted = f"{ech:02d}"
            remote_file_path = config['remote_path'].format(AAAA=AA, MM=MM, DD=DD) + config['filename_pattern'].format(AAAA=AA, MM=MM, DD=DD, RES=RES, ech=ech_formatted)
            local_dir = config['local_path'].format(AAAA=AA, MM=MM, DD=DD)
            local_file_path = os.path.join(local_dir, config['filename_pattern'].format(AAAA=AA, MM=MM, DD=DD, RES=RES, ech=ech_formatted))
            
            # Ensure local directory exists
            os.makedirs(local_dir, exist_ok=True)
            
            # Download file
            print(f"Downloading {remote_file_path} to {local_file_path}")
            sftp.get(remote_file_path, local_file_path)
    finally:
        sftp.close()

def run_next_program(prog):
    print(f"Starting the next program: {prog}")
    subprocess.run(['python3', prog])

if __name__ == "__main__":
    config = load_config()
    AA, MM, DD, RES, AA_next, MM_next, DD_next, AA_nn ,MM_nn,DD_nn = read_date()
    fetch_files(config, AA, MM, DD, RES)
    run_next_program('1-extract_fields.py')

