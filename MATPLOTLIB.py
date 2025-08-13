#MATPLOTLIB

#PROGRAM TO DRAW LINE CHART

"""import matplotlib.pyplot as r
x=[2,4,6,8,10]
y=[5,2,6,4,8]
r.plot(x,y,color="m",marker='+',markeredgecolor='b',markersize=10)
r.plot(x,marker="*")
r.plot(y)
r.show()



import matplotlib.pyplot as p
y=[10,20,30,40,50]
p.plot(y,color="m",linewidth=10,linestyle="dashdot")
'''IF WE GIVE ONLY ONE LIST IT WILL CONSIDER IT AS Y AXIS
AND TAKE THE VALUE OF X AXIS BY DEFAULT e.g [1,2,3,4,5]'''
p.show()"""

#PROGRAM TO DRAW BAR CHART

"""import matplotlib.pyplot as p
x=[0,1,2]
y=[20,30,40]
p.bar(x,y,width=0.5,color=["r","g","b"])
#p.bar(x,y,width=[0.2,0.5,0.6])
p.show()"""



"""import matplotlib.pyplot as p
x=[0,1,2]
y=[20,30,40]
p.bar(x,y,width=0.5,color=["r","g","b"],align="edge")
p.show()"""

#CREATING HORIZONTAL BAR GRAPH

"""import matplotlib.pyplot as p
x=[0,1,2]
y=[20,30,40]
p.barh(x,y,color="b")
p.show()"""

# CREATING HISTOGRAM
'''import matplotlib.pyplot as p 
p.hist([1,2,4,6,8,9,10,15,16,20],bins=[1,5,10,15,20])
#bins show range
p.show()'''

#CREATING MULTIPLE HISTOGRAM SIMULTANEOUSLY
"""import matplotlib.pyplot as p
a=[2,5,6,8,7]
b=[6,5,8,9,4]
p.hist([a,b])
p.show()"""

#IF WE DONT SPECIFY BINS PYPLOT WILL AUTO GENERATE RANGE
#e.g:
"""import matplotlib.pyplot as p
p.hist([1,4,7,12,13,15])
p.show()"""
#IF WE SPECIFY THE NUMBER OF BINS USING "bins=",THEN PYPLOT WILL CREATE NO OF  RANGES AS SPECIFIED
"""import matplotlib.pyplot as p
p.hist([1,4,7,12,13,15],bins=5)
p.show()"""
#CUMULATIVE HISTOGRAM
"""import matplotlib.pyplot as p
p.hist([1,4,7,12,13,15],bins=4,cumulative=True) #BY DEFAULT CUMULATIVE IS FALSE
p.show()"""

#TYPES OF HISTOGRAM
import matplotlib.pyplot as p
p.hist([1,4,7,12,13,15],bins=4, histtype="barstacked",align='mid',orientation='horizontal')
p.show()












