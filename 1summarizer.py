with open("notes.txt","r") as file:
    text=file.read().lower()
import string
for p in string.punctuation:
    text=text.replace(p,"")
words=text.split()
stop_words=["the","is","a","of","and","to","in","that","with","as"]
word_count={}
for word in words:
    if word not in stop_words:
        if word in word_count:
            word_count[word]=word_count.get(word,0)+1
        else:
            word_count[word]=1
sorted_words=sorted(word_count.items(),key=lambda X:X[1],reverse=True)
print("Important Keywords:\n")
for word,count in sorted_words[:5]:
    print(word,"-",count)