class Solution {
public:
    bool isAnagram(string s, string t) {
        multiset < char >ms1;
        multiset < char >ms2;
        for(char c: s){
            ms1.insert(c); }
        for(char c: t){
            ms2.insert(c);
        }
        return ms1 == ms2;
        }
    
};
