class Solution(object):
    def romanToInt(self, s):
   
        result = 0
        for i in range(len(s)): 
           
            if (s[i] == 'M'):
                if (i > 0 and s[i-1] == 'C'):
                    result += 900
                else:    
                    result += 1000

            elif (s[i] == 'D'):
                if (i > 0 and s[i-1] == 'C'):
                    result += 400
                else:
                    result += 500

            elif (s[i] == 'C'):
                if (i > 0 and s[i-1] == 'X'):
                    result += 90
                else:
                    result += 100

            elif (s[i] == 'L'):
                if (i > 0 and s[i-1] == 'X'):
                    result += 40
                else:
                    result += 50

            elif (s[i] == 'X'):
                if (i > 0 and s[i-1] == 'I'):
                    result += 9
                else:
                    result += 10

            elif (s[i] == 'V'):
                if (i > 0 and s[i-1] == 'I'):
                    result += 4
                else:
                    result += 5 

            else:
                result += 1

        return result
