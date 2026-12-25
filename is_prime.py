

def is_prime(n):

	if n <2:
		print(False)

	i =2

	while i*i <=n:
		if n%i == 0 :
			print(False)
		i+=1
	print(True)


is_prime(56)