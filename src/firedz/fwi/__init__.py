import pandas as pd
import numpy as np
import math 
from datetime import datetime, timedelta

# Get today's date and day length
def day_length(latitude):
    jourdu = datetime.now().timetuple().tm_yday
    delta = math.radians(23.44) * math.sin(math.radians(360.0 * (284.0 + jourdu) / 365.0))
    return (24.0 / math.pi) * math.acos(-math.tan(math.radians(latitude)) * math.tan(delta))

###################################################  FFMC  ###################################################

def calculate_ffmc(T, H, W,r, ffmc_prec):

    mo = 147.2 * (101.0 - ffmc_prec) / (59.5 + ffmc_prec)
    if r > 0.5 :
        rf=r-0.5 
        if mo<= 150.0:
            mo = mo + 42.5 * rf * np.exp(-100.0 / (251.0 - mo)) * (1.0 - np.exp(-6.93 / rf))
        else:
            mo = mo + 42.5 * rf * np.exp(-100.0 / (251.0 - mo)) * (1.0 - np.exp(-6.93 / rf))+0.0015*pow((mo-150.0),2)*pow(rf,0.5)
    
    
    ed = (0.942 * pow(H, 0.679)+ 11.0 * np.exp((H - 100.0) / 10.0) + 0.18 * (21.1 - T) * (1.0 - np.exp(-0.115 * H))  )
    if mo> ed :
        k0 = 0.424 * (1.0 - pow( H / 100.0, 1.7)) + 0.0694 * pow(W, 0.5) * (1.0 - pow(H / 100.0, 8))   
        kd = k0 * 0.581 * np.exp(0.0365 * T) 
        m = ed +(mo-ed) * pow(10.0,-kd)   
    else :    
        ew = (0.618 * pow(H, 0.753) + 10.0 * np.exp((H- 100.0) / 10.0) + 0.18 * (21.1 - T) * (1.0 - np.exp(-0.115 * H)) )
        if mo < ew : 
            k1 = 0.424 * (1.0 - pow((100.0 - H) / 100.0, 1.7)) + 0.0694 * pow(W, 0.5) * (1.0 - pow((100.0 - H) / 100.0, 8))
            kw = k1 *   0.581 * np.exp(0.0365 * T)
            m=ew- ( ew - mo ) * pow(10.0,-kw)
        else :
            m = mo
    new_ffmc = 59.5 * (250.0 - m) / (147.2 + m) 


    return max(0.0, min(101.0, new_ffmc))        
###################################################  DMC  ###################################################
def calculate_dmc(lat,T, H, r,dmc_prec):
    

    if r>1.5:
        re = 0.92 * r - 1.27
    
        mo = 20.0 + np.exp(5.6348 - dmc_prec / 43.43)
        if dmc_prec <= 33:
            b = 100.0 / (0.5 + 0.3 * dmc_prec)

        elif  33.0 < dmc_prec <= 65.0 :
            b = 14.0 - 1.3 * np.log(dmc_prec)

        else :
            b = 6.2 * np.log(dmc_prec) - 17.2

        mr = mo + 1000.0 * re / (48.77 + b * re)
        pr = 244.72 - 43.43 * np.log(mr - 20.0)
        if pr > 0.0:
            dmc_prec=pr
        else:
            dmc_prec=0.0

    if T < -1.1 :
        T=-1.1
    dl=day_length(lat)
    k = (1.894* (T + 1.1)* (100.0 - H)* dl * 0.000001)
    
    new_dmc=  dmc_prec + 100.0 * k
    return max(0.0, new_dmc)
###################################################  DC  ###################################################

def calculate_dc(lat,T, r, dc_prec):
    new_dc=dc_prec

    if r > 2.8:
        rd = 0.83 * r - 1.27
        qo= 800.0 * np.exp(-dc_prec / 400.0) 
        qr = qo + 3.937 * rd
        dr=400.0 * np.log(800.0 / qr)
        dl=day_length(lat)

        v=0.36 * (T + 2.8) + dl
        new_dc= dr +0.5 * v

    return max(0.0, new_dc)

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
        bui = dmc - (1.0 - 0.8 * dc /( dmc + 0.4 * dc )) * (0.92 + pow(0.0114 * dmc, 1.7))

    #FWI 
    if bui <= 80.0 :
       f =0.626 * pow (bui,0.809) + 2
    else:
        f = 1000.0/(25.0 + 108.64 * np.exp(-0.023 * bui))
     
    fwi_i= 0.1 * isi * f 
    if fwi_i > 1:
        fwi = np.exp(2.72 * pow(0.434 * np.log(fwi_i),0.647) )
    else :
        fwi = fwi_i
    return max(0.0, fwi),max(0.0,fwi_i), isi,bui 
