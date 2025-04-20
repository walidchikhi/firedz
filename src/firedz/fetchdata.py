#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
fetchdata : some functions to fetch data from remote server
"""
# FireDz

import json
import paramiko
import os
import subprocess


class FetchData:
    
    def create_sftp_client(host, port, username, password):
        client = paramiko.SSHClient()
        client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        try:
            client.connect(host, port, username, password)
        except Exception as e:
            print(f"Failed to connect to {host}. Error: {e}")
            exit(1)
        return client.open_sftp()

    def fetch_files(AA,
                    MM,
                    DD,
                    RES, 
                    ech_ranges,
                    local_path,
                    remote_path,
                    filename_pattern,
                    host,
                    username,
                    password):
        
        sftp = create_sftp_client(host, 22, username,password)
        try:
            for ech in range(ech_ranges[0], ech_ranges[1] + 1, ech_ranges[2]):
                ech_formatted = f"{ech:02d}"
                remote_file_path = remote_path.format(AAAA=AA, MM=MM, DD=DD) + filename_pattern.format(AAAA=AA, MM=MM, DD=DD, RES=RES, ech=ech_formatted)
                local_dir = local_path.format(AAAA=AA, MM=MM, DD=DD)
                local_file_path = os.path.join(local_dir, filename_pattern.format(AAAA=AA, MM=MM, DD=DD, RES=RES, ech=ech_formatted))
                
                # Ensure local directory exists
                os.makedirs(local_dir, exist_ok=True)
                
                # Download file
                print(f"Downloading {remote_file_path} to {local_file_path}")
                sftp.get(remote_file_path, local_file_path)
        finally:
            sftp.close()

