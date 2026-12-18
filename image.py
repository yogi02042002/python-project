def old():
    with open("img.jpg","rb") as file:
        image_data = file.read()
        print(image_data)
        return image_data
saved_image = old()

def new(data):

    with open("newimg1.jpg","wb") as file:
         file.write(data)

new(saved_image)

    
