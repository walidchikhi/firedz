import pandas as pd
import numpy as np
from datetime import date


# Get today's date
today = date.today()
###################################################  FFMC  ###################################################

def calculate_ffmc(T, H, W,r, prev_ffmc=85):

    mo = 147.2 * (101 - prev_ffmc) / (59.5 + prev_ffmc)
    if r > 0.5 :
        rf=r-0.5 
        if mo<= 150:
            mo = mo + 42.5 * rf * np.exp(-100.0 / (251.0 - mo)) * (1.0 - np.exp(-6.93 / rf))
        else:
            mo = mo + 42.5 * rf * np.exp(-100.0 / (251.0 - mo)) * (1.0 - np.exp(-6.93 / rf))+0.0015*pow((mo-150),2)*pow(rf,0.5)
    
    
    ed = (0.942 * pow(H, 0.679)+ 11.0 * np.exp((H - 100.0) / 10.0) + 0.18 * (21.1 - T) * (1.0 - np.exp(-0.115 * H))  )
    if mo> ed :
        k0 = 0.424 * (1.0 - pow( H / 100.0, 1.7)) + 0.0694 * pow(W, 0.5) * (1.0 - pow(H / 100.0, 8))   
        kd = k0 * 0.581 * np.exp(0.0365 * T) 
        m = ed +(mo-ed) * pow(10,-kd)   
    else :    
        ew = (0.618 * pow(H, 0.753) + 10.0 * np.exp((H- 100.0) / 10.0) + 0.18 * (21.1 - T) * (1.0 - np.exp(-0.115 * H)) )
        if mo < ew : 
            k1 = 0.424 * (1.0 - pow((100.0 - H) / 100.0, 1.7)) + 0.0694 * pow(W, 0.5) * (1.0 - pow((100.0 - H) / 100.0, 8))
            kw = k1 *   0.581 * np.exp(0.0365 * T)
            m=ew- ( ew - mo ) * pow(10,-kw)
        else :
            m = mo
    new_ffmc = 59.5 * (250.0 - m) / (147.2 + m) 


    return max(0, min(101, new_ffmc))        
###################################################  DMC  ###################################################
def calculate_dmc(T, H, r, prev_dmc=6):
    
    #month = datetime.now(s).strftime("%b")
    Le = [6.5, 7.5, 9.0, 12.8, 13.9, 13.9, 12.4, 10.9, 9.4, 8.0, 7.0, 6.0]

    if r>1.5:
        re = 0.92 * r - 1.27
    
        mo = 20.0 + np.exp(5.6348 - prev_dmc / 43.43)
        if prev_dmc <= 33:
            b = 100.0 / (0.5 + 0.3 * prev_dmc)

        elif  33 < prev_dmc <= 65 :
            b = 14.0 - 1.3 * np.log(prev_dmc)

        else :
            b = 6.2 * np.log(prev_dmc) - 17.2

        mr = mo + 1000.0 * re / (48.77 + b * re)
        pr = 244.72 - 43.43 * np.log(mr - 20.0)
        if pr < 0:
            pr=0

    if T < -1.1 :
        T=-1.1
    k = (1.894* (T + 1.1)* (100.0 - H)* Le[today.month]* 0.000001)

    new_dmc=  prev_dmc + 100.0 * k
    return max(0, new_dmc)
###################################################  DC  ###################################################

def calculate_dc(T, r, prev_dc=15):
    new_dc=prev_dc
    Lf = [-1.6, -1.6, -1.6, 0.9 , 3.8, 5.8, 6.4, 5.0, 2.4, 0.4, -1.6, -1.6]

    if r > 2.8:
        rd = 0.83 * r - 1.27
        qo= 800 * np.exp(-prev_dc / 400) 
        qr = qo + 3.937 * rd
        dr=400 * np.log(800 / qr)
        v=0.36 * (T + 2.8) + Lf[today.month]
        new_dc= dr +0.5 * v
     
    return max(0, new_dc)

def calculate_fwi(ffmc, dmc, dc,W):
    #ISI
    fWIND = np.exp(0.05039 * W)
    m = 147.2 * (101.0 - ffmc) / (59.5 + ffmc)
    fF = 91.9 * np.exp(-0.1386 * m) * (1.0 + pow(m, 5.31) / 49300000.0)
    isi = 0.208 * fWIND * fF
    
    #BUI
    if dmc <= 0.4 * dc:
        bui = 0.8 * dmc * dc * ( dmc +0.4 * dc ) 
    else:
        bui = dmc - (1 - 0.8 * dc /( dmc + 0.4 * dc )) * (0.92 + pow(0.0114 * dmc, 1.7))

    #FWI 
    if bui <= 80 :
       f =0.626 * pow (bui,0.809) + 2
    else:
        f = 1000/(25 + 108.64 * np.exp(-0.023 * bui))
     
    fwi_i= 0.1 * isi * f 
    if fwi_i > 1:
        fwi = np.exp(2.72 * pow(0.434 * np.log(fwi_i),0.647) )
    else :
        fwi = fwi_i
    return max(0, fwi),max(0,fwi_i), isi,bui 

def process_fwi_data(file_path):
    df = pd.read_csv(file_path).dropna(axis=1, how="all")  # Removes empty columns


    # Ensure correct column names
    required_columns = {'Temperature', 'humidite', 'Wind', 'preceptation'}
    missing_columns = required_columns - set(df.columns)
    
    if missing_columns:
        raise ValueError(f"Missing column(s) in CSV: {missing_columns}")

    df['FFMC'] = df.apply(lambda row: calculate_ffmc(row['Temperature'], row['humidite'],row['Wind'] ,row['preceptation']), axis=1)
    df['DMC'] = df.apply(lambda row: calculate_dmc(row['Temperature'], row['humidite'], row['preceptation']), axis=1)
    df['DC'] = df.apply(lambda row: calculate_dc(row['Temperature'], row['preceptation']), axis=1)
    df['FWI'] = df.apply(lambda row: calculate_fwi(row['FFMC'], row['DMC'], row['DC'],row['Wind'])[0], axis=1)
    df['FWI_inter'] = df.apply(lambda row: calculate_fwi(row['FFMC'], row['DMC'], row['DC'],row['Wind'])[1], axis=1)
    df['ISI'] = df.apply(lambda row: calculate_fwi(row['FFMC'], row['DMC'], row['DC'],row['Wind'])[2], axis=1)
    df['BUI'] = df.apply(lambda row: calculate_fwi(row['FFMC'], row['DMC'], row['DC'],row['Wind'])[3], axis=1)

    return df

# File path
file_path = "/Users/imad/Desktop/fire_indexes/input.csv"

# Process data
try:
    df_result = process_fwi_data(file_path)
    output_path = "/Users/imad/Desktop/fire_indexes/output.csv"
    df_result.to_csv(output_path, index=False)
    print(f"FWI calculations completed. Output saved to: {output_path}")
except Exception as e:
    print(f"Error: {e}")

