class Solution:
    def intToRoman(self, num):
        val_to_roman = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I"),
        ]
        
        result = []
        
        for value, symbol in val_to_roman:
            if num == 0:
                break
            # Find how many times this symbol fits into the remaining num
            count, num = divmod(num, value)
            result.append(symbol * count)
            
        return "".join(result)
