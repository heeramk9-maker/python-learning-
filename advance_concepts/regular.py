import re
text='The quick brown fox jumps over the lazy dog'

# search for a pattern 
match = re.search('brown',text)
if match:
    print("Match found:", match) 
    print("start index:",match.start())
    print('end index:',match.end())
    
# find all occurances of a pattern
matches = re.findall('the',text,re.IGNORECASE)
print("All matches:",matches)

new_text=re.sub('fox','cat',text)
print("After substitution:",new_text) 