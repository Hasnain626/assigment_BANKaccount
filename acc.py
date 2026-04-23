class Bankaccount: 
	Owner=""
	balance=""
	def __init__(self,owner,balance):
	    self.owner=owner
	    self.balance=balance

	def deposite(self,ammount):
	    self.balance=ammount
	    print(self.owner," deposited PKR",ammount,"|New Balance: PKR", self.balance)    

acc1=Bankaccount("Ali" ,5000)
acc2=Bankaccount("sara",120000)
acc1.deposite(500)
acc2.deposite(120000)

