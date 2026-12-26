'''
tokens --> tokens are the building block for a script..
keywords,literals,identifiers,punctuators,variables,operators...
keywords-->keywords are the reserved words in python
there are 35 keywords in python which have their own meaning..
if,else,for,while,True,False,None,etc...
All keywords are lower keys except True,False,None...

Variables-->it is a storage placeholder.it is named memory location..
which holds the value...
we  can even use underscore(_) as a variable, we can start with uppercase,lowercase letters..
but we cannot start with a number and symbol, we also cannot have spaces in between
name = "harshitha"
place = "vizag"
batch = "DA-VSP-010"
age = 9
print(name)
#print(age)
print(place)
print(batch)
#print(harshitha)
#3place = 'vizag'
#%btach = 'da'
email_id = 'indukuriharshitha77@gmail.com'
print(email_id)
_ = 5#underscore as a temp variable
print(_)
#True = 45#cannot use keywords variable names
#print (True)
true = 45
print(true)
#multiassignment of variables
a=10
#a,b=15,'codegnan',67#valueerror
a,b='a','codegnan'
a,b=b,a
print(a)
print(b)
a,b,v,c,n = 1,34,5.7,True,'harshitha'
print(v)
print(c)
a = 'codegnan'
b = 34
print(a)
print(b)
idnetifiers-->names given to variables functions classes modules....
they also follow the rules of variables...


#Literals-->these are the constants assigned to a variables
name= "codegnan"
age = 34
price = 34.56
validation = False
print(type(validation))
print(type(age))
print(type(name))
#Punctuators-->they help us in storing data---(),{},[]
#[]-->Lists,()-->Tuples,{}-->dictionaries and sets
#Operators-->operators perform operations over operands
#+,-,*,/,**,%(modulus),//

price = 1250
discount = 0.10
tax = 0.05
bill = (price - (price*discount))
final_bill = bill + (bill*tax)
print(final_bill)
#Data Types--> Built-in data types --> Numeric datatypes,Boolean data type
#None type,sequences (Collections)--> strings,lists,tuples,sets,dictionaries
#(Mapping)
#Python by default allows type (Implicit)

#Numeric --> int,float,complex
#integer--> fixed quantities 0-9 --> base10 
age = 20
print(age)
print(type(age))
#float --> discount,prices,temp,pressure,humidity,power,voltage....
discount = 0.5
temperature = 33.5
pressure = 12.89
rainfall = 34.78
print(rainfall)
print(dicount)
print (type(temperature))
#complex --> real and imaginary
#i is not used here....."j" is used
data = 2+3j
print(data)
print(type(data))
#boolean --> validations True/False
valid = True
print(valid)
print(type(valid))
#type conversion or type casting -->converting one type to another type
#int --> float,complex,bool
#every built-in data type is a buit-in function
age = 34
b = float(age)
print(b)
print(type(b))
c = float()
print (c)
d = complex(age)#converting to complex type....
print(d)
e = bool (age)
print(e)
print(type(e))

#float --> int,bool,complex
a = False
print(a)
print(int(a))
print(bool(a))
print(complex(a))

#complex --> int,float,bool
b = 356+89j
print(int(b.real))
print(float(b.real))
print(bool(b.real))
'''







