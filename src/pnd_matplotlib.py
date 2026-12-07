import matplotlib.pyplot as mt

x = [1,2,3,4,5]
y1 = [400 , 500 , 20000 , 3000, 4000]
y2 = [4000 , 5000 , 2000 , 300, 400]
x1 = [1,2,3,4,5,1,2,4,6,7,8,4,3,3]


mt.plot(x,y1,color='green',linestyle='-',marker='o',linewidth=3,markersize=9 )
mt.grid(True)
mt.xlabel('Day Id')
mt.ylabel('Salary')
mt.title('Salary graph')
mt.show()

mt.figure(figsize=(9,5))
mt.subplot(1,2,1)
mt.plot(x,y1, color='red')
mt.title('Salary')
mt.xlabel('day id')
mt.ylabel('salary of 1st employees')

mt.subplot(1,2,2)
mt.title('Salary')
mt.xlabel('day id')
mt.ylabel('salary of 2nd employees')
mt.plot(x,y2, color='blue')

mt.show()

mt.bar(x,y1, color='purple')
mt.title('Salary')
mt.xlabel('day id')
mt.ylabel('Salary')
mt.show()

mt.hist(x1,bins=5, color='red')
mt.show()
mt.scatter(x,y1, color='red', marker='x')
mt.show()

labels = ['A','B','C','D']
sizes = [10,40,20,50]
colors = ['red','seagreen','lightblue','purple']
explode = (0.2,0,0,0)
mt.pie(sizes,labels=labels,colors=colors,autopct='%1.1f%%', explode=explode) 
mt.show()