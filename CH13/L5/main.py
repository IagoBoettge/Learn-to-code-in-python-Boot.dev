def area_sum(rectangles):
    area_total = 0
    for rectangle in rectangles:
       height = rectangle["height"]
       width = rectangle["width"]
       area = height * width
       area_total += area
    return area_total

            
    
