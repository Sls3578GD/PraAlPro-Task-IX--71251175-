file1 = input("INPUTFIRSTFILE : ")
file2 = input("INUTSECONDFILE : ")

with open(file1, 'r') as f1:
    line1 = f1.readlines()

with open(file2, 'r') as f2:
    line2 = f2.readlines()

max_line = max(len(line1), len(line2))

difference = False
print("\n=== FILE DIFFERENCE ===\n")

for i in range(max_line):
    text1 = line1[i].strip() if i < len(line1) else "(NOLINEDETECTED!)"
    text2 = line2[i].strip() if i < len(line2) else "(NOLINEDETECTED!)"
    
    if text1 != text2:
        difference = True
        print(f"DIFFERENCELINE-{i+1}")
        print(f"File 1 : {text1}")
        print(f"File 2 : {text2}")
        print("-" * 40)

if not difference:
    print("ALLFILEISSAME!!.")