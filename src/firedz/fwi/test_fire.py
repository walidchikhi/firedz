

# File path
input_path = "/Users/imad/Desktop/fire_indexes/input_data/input.csv"
prec_path = "/Users/imad/Desktop/fire_indexes/input_data/prec.csv"
# Process data
try:
    df_result = process_fwi_data(input_path,prec_path)
    output_path = "/Users/imad/Desktop/fire_indexes/output_data/output.csv"
    df_result.to_csv(output_path, index=False)
    print(f"FWI calculations completed. Output saved to: {output_path}")
    #creat and save the new prec.csv file 
    new_prec_df = df_result[['lat', 'lon', 'FFMC', 'DMC', 'DC']]
    #rename the first line so it will correspond to the script once it's used again
    new_prec_df.columns = ['lat', 'lon', 'ffmc_prec', 'dmc_prec', 'dc_prec']
    new_prec_df.to_csv(prec_path,index=False)
except Exception as e:
    print(f"Error: {e}")
    
