#!/usr/bin/python

import os
import os.path
import sys
import math
import errno

# File Reading
FilePath = str(sys.argv[1])
dirPath = os.path.dirname(FilePath)
filename = os.path.basename(FilePath)

if FilePath.endswith(".cv"):

    measurement = open(FilePath, "r")
    measurement_corr = open(FilePath + filename[:-3] + "_Series_Corr.cv","w")
    meas_lines = measurement.readlines()
    angfreq = float(meas_lines[31].split()[-2])*2*math.pi

    BeginFlag = False;
    for line in meas_lines:

        if line.strip() == "CV Measurement":
            line_corr = line.strip() + " (Capacitance converted to series model)\n"
            measurement_corr.write(line_corr)
            continue           
             
        if line.strip() == "BEGIN":
            measurement_corr.write(line)
            BeginFlag = True
            continue    
                   
        if BeginFlag and line.strip() != 'END':
            Cp = float(line.split()[1])
            Rp = 1/float(line.split()[2])
            Cs = str((1 + angfreq**2 * Rp**2 * Cp**2)/(angfreq**2 * Rp**2 * Cp))
            
            line_corr = line.split()[0] + '\t' + Cs + '\t' + line.split()[2] + '\t' + line.split()[3] + '\t' + line.split()[4] + '\n'
            measurement_corr.write(line_corr)
            continue
        measurement_corr.write(line)  

    measurement.close()
    measurement_corr.close()
    print 'Series CV: ' + FilePath[:-3] + '_Series_Corr.cv'


