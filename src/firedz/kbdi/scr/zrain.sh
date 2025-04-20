#!/bin/bash
mkdir precip_2023 
for m in $(seq -f "%02g" 5 1 12) ; do
    # Get the number of days in the current month
    days_in_month=$(cal ${m} 2023 | awk 'NF {DAYS = $NF}; END {print DAYS}')
    for d in $(seq -f "%02g" 1 1 ${days_in_month}) ; do
    #for d in $(seq -f "%02g" 1 1 1) ; do
        export MM=$(printf "%02g" ${m})
        export DD=$(printf "%02g" ${d})
        if [ ${d} -eq 1 ]; then
            if [ ${m} -eq 7 ]; then
                export MMprec=06
                export DDprec=30
            else
                export MMprec=$(printf "%02g" $((10#$m-1)))
                prev_month_days=$(cal ${MMprec} 2023 | awk 'NF {DAYS = $NF}; END {print DAYS}')
                export DDprec=$(printf "%02g" ${prev_month_days})
            fi
        else
            export MMprec=$(printf "%02g" ${m})
            export DDprec=$(printf "%02g" $((10#$d-1)))
        fi
	./edf namel_acpluie /fennecData/data/chprod/AROME/FULLPOS/2023/${MM}/${DD}/r00/FULLPOS_2023${MM}${DD}00_0024 
	mv ASCII.FULLPOS_2023${MM}${DD}00_0024 precip_2023/precip_2023${MM}${DD}
	rm INFO.FULLPOS_2023${MM}${DD}00_0024 
	#for i in $(seq -f "%02g" 0 1 24); do 
		#export II=$(printf "%02g" ${i})
	#	./edf namel_tmax /fennecData/data/chprod/ISLEM/${MM}/${DD}/r0/FULLPOS+2018${MM}${DD}00_${i}
        #./edf namel_tmax /fennecData/data/chprod/ISLEM/${MM}/${DD}/r0/FULLPOS+2018${MM}${DD}00_12
        #./edf namel_acpluie /fennecData/data/chprod/ISLEM/${MMprec}/${DDprec}/r0/FULLPOS+2018${MMprec}${DDprec}00_24
        #mv ASCII.FULLPOS+2018${MM}${DD}00_12 tmax_2018${MM}${DD}
        #mv ASCII.FULLPOS+2018${MMprec}${DDprec}00_24 acpluie_2018${MMprec}${DDprec}
        #rm INFO.FULLPOS+2018*
        #done
        #rm INFO.FULLPOS+2018rec}00_24
        #python3 kbdi_origine.py
        #python3 kbdi_onm.py

        #sleep 45s
    done
done
