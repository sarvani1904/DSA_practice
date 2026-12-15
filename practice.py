
#1
def lcm(a,b):
    i=max(a,b)
    while(i<=(a*b)):
       if(i%a==0 and i%b==0):
         return i     
       i+=1

# print(lcm(12,16))
#lcm least num pos that is divisible by two or more nums perfectly
#lcm lies between max of num and product of nums
#3 important!!! break after the first number for which the condition satisfies to get least num:lcm


#2
#gcd greatest number that divides two or more given values perfectly
#max possible value of hcf is min of the numbers given
#min value of gcd is 1 if both are prime
#reverse the loop cause we want highest so start from n=min(a,b)

def gcd(a,b):
    n=min(a,b)
    while(n>=1):
        if(a%n==0 and b%n==0):
            return n
        n-=1

# print(gcd(10,11))


#3
def dec_to_bin(n):
    binary = ""
    while n > 0:
        r = n % 2
        binary = str(r) + binary
        n = n // 2
    return binary

# print(dec_to_bin(10))


#4
def bin_to_dec(n):
    decimal = 0
    power = 0
    while n > 0:
        r = n % 10
        decimal += r * (2 ** power)
        power += 1
        n = n // 10
    return decimal

# print(bin_to_dec(1010))


#5
#remove duplicates from array using dictionary
#dictionary does not allow duplicate keys

def remove_duplicates(arr):
    d = {}

    for i in arr:
        if i not in d:
            d[i] = 1

    return list(d.keys())

arr = [1, 2, 3, 2, 4, 1, 5]
print(remove_duplicates(arr))


#6
#k rotations using swapping
#for right rotation start from last index and swap till first index
#repeat the process k times

def k_rotations(arr, k):
    n = len(arr)
    k = k % n

    for j in range(k):
        for i in range(n-1, 0, -1):
            temp=arr[i]
            arr[i]=arr[i-1]
            arr[i-1]=temp

    return arr

arr = [1, 2, 3, 4, 5]
print("rot",k_rotations(arr, 2))

#7
#pascal's triangle using single list
#first and last elements are always 1
#middle elements are sum of previous row adjacent elements
#using temp list to store the next row

def pascal(n):
    arr = [1]
    for i in range(n):
        print(arr)
        temp = [1]
        for j in range(1, len(arr)):
            temp.append(arr[j] + arr[j-1])
        temp.append(1)
        arr = temp

# pascal(5)

#using two pointers l=left whiach has start index=0 and r is right end index=length-1
def is_pal(s):
    n=len(s)
    l=0
    r=n-1
    while(l<r):
        if(s[l]!=s[r]):
            return False
        l+=1
        r-=1
    return True    

print(is_pal("hello"))

def print_substrings(s):
    for i in range(len(s)):
        sub=""
        for j in range(i,len(s)):
            sub+=s[j]
            print(sub)
print_substrings("cat")           


def max_substring_without_dup(s):
    max_len=0
    longest=""
    for i in range(len(s)):
        sub=""
        for j in range(i,len(s)):
            if(s[j] in sub):
                break
            sub=sub+s[j]
        if(len(sub)>max_len):
            max_len=len(sub)
            longest=sub 
    return longest       
    
# print(max_substring_without_dup("bbccdaabb"))    

def max_palindromic_substring(s):
    longest=""
    for i in range(len(s)):
        sub=""
        for j in range(i,len(s)):
            sub=sub+s[j]
            if(is_pal(sub)):
               if(len(sub)>len(longest)):
                  longest=sub    
    return longest     
    
print(max_palindromic_substring("bbccdcaabb"))  


