s1={9,7,8}
s2={'x','y','z'}
s3=list(zip(s1,s2))
print(s3,"\n")

list1=[2,3,4,5]
list2=[5,1,9,6]
for x,y in zip(list1,list2[::-1]):
    print(x,y)

stocks=['reliance','infosys','tcs']
prices=[400,679,283]
new_dict={stocks:prices for stocks,
          prices in zip(stocks,prices)}
print(format(new_dict))