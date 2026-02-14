# Made by Luboš Kulhan | alias: Adam Kaiser
def max_sum(x,y):
    try:
        output = [[]]
        output.clear() # To get rid of the empty list at nested list creation.
        i = 0
        # Shorter list will be appended by zeroes to match the longer list lenght. 
        if len(x) > len(y):
            x_y_odecet = len(x) - len(y)
            while i < x_y_odecet:
                y.append(0)
                i += 1
        else:
            x_y_odecet = len(y) - len(x)
            while i < x_y_odecet:
                x.append(0)
                i += 1
        i = 0
        # Loop to append max and sum of numbers x[i] and y[i].
        while i < len(x): # i < len(y) will work too.
            x_1 = x[i]
            y_1 = y[i]
            max_value = max(x_1, y_1)
            suma = x_1 + y_1
            output.append([max_value,suma])
            i += 1
        return output
    except:
        error = "ERROR - max_sum(x,y) could not read list1 (x) or list2 (y)."   # Error handler for incorrect input
        return error
