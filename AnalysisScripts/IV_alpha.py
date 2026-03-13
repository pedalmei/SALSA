import sys
import numpy as np
from scipy import interpolate

# Voltage to evaluate leakage current
Vbias = 80 #V


f = sys.argv[1]
if not f.endswith(".iv"):
    print "Not an IV file"
else:
    IVFile = open(sys.argv[1], 'r')
    IVXData = []
    IVYData = []
    # Reading file
    lastline = ''
    annealing = ''
    BeginFlag = False
    for line in IVFile.readlines():
        if line.strip() == "BEGIN":
            BeginFlag = True
            continue
        if line.strip() == "END":
            break
        if lastline == ':annealing time [min]':
            annealing = line.strip()
        if BeginFlag:
            IVXData.append(line.split()[0])
            IVYData.append(line.split()[1])
        lastline = line.strip()
        
    
    npIVXData = abs(np.array([float(i) for i in IVXData]))
    npIVYData = abs(np.array([float(i) for i in IVYData]))
    
    InterpData = interpolate.interp1d(npIVXData, npIVYData)
    
    print "Leakage Current:" + str(InterpData(Vbias)) + ", Anealing:" + annealing + ", Voltage:" + str(Vbias)







