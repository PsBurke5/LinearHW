from fitting_functions import *
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

data = np.genfromtxt('tips.csv', delimiter=',', skip_header=1)
bill = data[:,0]
tip = data[:,1]

slope, intercept, r_value, p_value, std_err = stats.linregress(bill, tip)

print_equation(slope, intercept, 'Bill ($)', 'Tip ($)')
# the equation of the line is: y = 0.18221473439316574 Bill ($)/Tip ($) x+ -0.29226745918876595 Bill ($)

plt.plot(bill, tip, 'o')
plt.plot(bill, slope*bill + intercept)

plt.xlabel('Bill ($)')
plt.ylabel('Tip ($)')
plt.title('Tip vs. Bill')

plt.show()

pct_tip = data[:,6]

slope, intercept, r_value, p_value, std_err = stats.linregress(bill, pct_tip)

print_equation(slope, intercept, 'Bill ($)', 'PctTip (%)')
#the equation of the line is: y = 0.04881243662941921 Bill ($)/PctTip (%) x+ 15.509648231754028 Bill ($)

plt.plot(bill, pct_tip, 'o')
plt.plot(bill, slope*bill + intercept)

plt.xlabel('Bill ($)')
plt.ylabel('PctTip (%)')
plt.title('Percent Tip vs. Bill')

plt.show()
