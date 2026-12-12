f=open("poems.txt")
c=f.read()
if("twinkle" in c):
    print("Twinkle is present in the content.")
else:
    print("The word twinkle is not present in the content.")
f.close()