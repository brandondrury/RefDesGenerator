
#This list is the quantity needed for MPN.   
# Get these QTYs from the customer's BOM.
# If you have the QTY's on the EBOM, go to Notepad++ and replace /r/n with a comma.
# The result shoudl look like this.


#  --------------- EDIT THIS ------------------

qty_needed = [ 55,55,50,55,55,50,35,55,55,55,55,0,55 ]


#  END OF EDIT THIS










###  -----  DO NOT TOUCH ANYTHING BELOW THIS LINE ###

prefix = ["A", "B", "C", "D", "E","F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V","W", "X","Y", "Z"]

# GENERATE 26^2 ref des using AA, AB, AC, for all letters.
refdes_prefix_prep = []
count = 0
for i in prefix:
	while ( count < 26):
		#print(i + prefix[count])
		refdes_prefix_prep.append(i + prefix[count])
		count = count + 1
	count = 0

#print (refdes_prefix_prep)

prefix_count = 0

for i in qty_needed:
	#length = len(i)

	ref_des_list = []
	for i in range(0,i):
		ref_des = refdes_prefix_prep[prefix_count] + str(i)
		#print(ref_des)
		ref_des_list.append(ref_des)
		#print(i)

	#print ( ref_des_list)
	#print(*ref_des_list)
	print(', '.join(ref_des_list))


	prefix_count = prefix_count + 1

