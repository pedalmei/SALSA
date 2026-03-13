import ROOT
import sys 
import subprocess
import os

print '###################### test1'

tctFile = open(sys.argv[1], 'r')
newfilemeta = []
for line in tctFile.readlines():
    newfilemeta.append(line)
    if line.split(':')[0] == 'zVector':
        break
    if line.split(':')[0] == 'lambdaLaser':
        if line.split(':')[1].strip() == '660': 
            Laser = 'Red'
        else:
            Laser = 'InfraRed'
    if line.split(':')[0] == 'illumDirect':
        Direction = line.split(':')[1].strip() 


subprocess.call(['edge_tree', sys.argv[1]])
print '###################### test2'
f = ROOT.TFile(sys.argv[1] + '.root')
f.ls()
t=f.Get("edge")
#t.Draw("-Q50:Vbias", "Temp > -5", "l")
#t.Draw("-Q50:Vbias", "Temp < -5 && Temp > -15", "lsame")
#t.Draw("-Q50:Vbias", "Temp < -15", "lsame")
p = t.GetPlayer()
p.SetScanRedirect(True)
FileName = sys.argv[1].split('/')[-1].split('.')[0]
#filename0C = FileName + "0C.tctcc"
#filenamen10C = FileName + "-10C.tctcc"
filenamen20C = FileName + Laser + Direction + "-20C.tctcc"
os.chdir(os.path.dirname(sys.argv[1]))
#p.SetScanFileName(filename0C)
#t.Scan("-Q50:Vbias", "Temp > -5", "l")
#p.SetScanFileName(filenamen10C)
#t.Scan("-Q50:Vbias", "Temp < -5 && Temp > -15", "lsame")
p.SetScanFileName(filenamen20C)
t.Scan("-Q50:Vbias", "Temp < -15", "lsame")



'''
# Parsing the final result for 0C file
file0C = open(filename0C, "r")
newfile = []
Flag = 0
for line in file0C.readlines():
    if Flag == 1:
        newfile.append('BEGIN\n')
        Flag = 0
    if line.replace('*', '').strip() == '':
        continue
    newfile.append(line.split('*')[3].strip() + '\t' + line.split('*')[2].strip() + '\n')
    if line.split('*')[3].strip() == 'Vbias':
        Flag = 1
newfile.append('END\n')
file0C.close()

file0C = open(filename0C, 'w')
for line in newfilemeta:
    file0C.write(line)
for line in newfile:
    file0C.write(line)
file0C.close()

# Parsing the final result for -10C file
filen10C = open(filenamen10C, "r")
newfile = []
Flag = 0
for line in filen10C.readlines():
    if Flag == 1:
        newfile.append('BEGIN\n')
        Flag = 0
    if line.replace('*', '').strip() == '':
        continue
    newfile.append(line.split('*')[3].strip() + '\t' + line.split('*')[2].strip() + '\n')
    if line.split('*')[3].strip() == 'Vbias':
        Flag = 1
newfile.append('END\n')
filen10C.close()

filen10C = open(filenamen10C, 'w')
for line in newfilemeta:
    filen10C.write(line)
for line in newfile:
    filen10C.write(line)
filen10C.close()

'''

# Parsing the final result for -20C file
filen20C = open(filenamen20C, "r")
newfile = []
Flag = 0
for line in filen20C.readlines():
    if Flag == 1:
        newfile.append('BEGIN\n')
        Flag = 0
    if line.replace('*', '').strip() == '':
        continue
    newfile.append(line.split('*')[3].strip() + '\t' + line.split('*')[2].strip() + '\n')
    if line.split('*')[3].strip() == 'Vbias':
        Flag = 1
filen20C.close()

filen20C = open(filenamen20C, 'w')
for line in newfilemeta:
    filen20C.write(line)
for line in newfile:
    filen20C.write(line)
newfile.append('END\n')
filen20C.close()
sys.exit()
