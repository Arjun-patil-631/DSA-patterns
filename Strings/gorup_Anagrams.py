#group words by anagram
"""a anagram is a word formed by arranging the letters of the word
like [ate, tae, eat, aet] these are anagram 
so we need to arrange the anagram in strings in form of different anagram groups

Now lets talk about the approach and how im gonna solve this problem

as we will be given the different arangements we need need to show that they belong to this group
and if we sort any string of same anagram group it will give the same result 
ex:
    [ate, tae, eat, aet]  will be [aet, aet, aet, aet] 
    so we can make this as the key for what we have to separate them

steps:
first make a dict "groups"
then start iterating the given strings for each word
    make the sorted string as key for first entry
    if the key does'nt exists in "groups" make a list for it 
        i.e, groups[key]=[]
    else if it already exists just make:  groups[key].append(word)
and return the list of group values

"""

#code:
class Solution:
    def groupAnagrams(self, strs):
        groups={}
        for word in strs:
            key="".join(sorted(word))

            if key not in groups:
                groups[key]=[]
            groups[key].append(word)

        return list(groups.values())
    