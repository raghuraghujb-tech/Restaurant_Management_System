class Food:
    def __init__(self):
        self.food_id = 0
        self.name = ' '
        self.food_price = 0.0

    def display(self):
        print('Food ID :', self.food_id)
        print('Food Name :', self.name)
        print('Food Price :',self.food_price)

#single level inheritance:
class FoodItem(Food):
    def __init__(self):
         self.food_id = 0
         self.name = ''
         self.food_price = 0.0
         self.category = ''

    def display_category(self):
         print('Food Category :',self.category)

class Restaurant:
    def __init__(self):
        self.food_items = [] #added result
        self.cart=[]
        self.order_history=[]
# CREATE OPERATION:
    def add_food(self):
        food = FoodItem()
        print('***** ADD THE FOOD *****')
        food.food_id = int(input('Enter the food id : '))
      
        for i in self.food_items:
            if i.food_id == food.food_id :
                print('Food ID already exists')
                return 
        food.name = input('Enter the food name : ')
        food.food_price = float(input('Enter the food price : '))
        food.category = input('Enter the food category : ')

        self.food_items.append(food)
        print('Food added Successfully!...')

#READ OPERATION:
    def read_food(self):
        print('***** FOOD LIST *****')
        if len(self.food_items) == 0:
            print('No food items available')
            return
        for i in self.food_items:
            i.display()
            i.display_category()
            print('')

#UPDATE OPERATION:
    def update_food(self):
        print('***** UPDATE THE FOOD ITEM *****')
        id = int(input('Enter the Food ID to update : '))
        for i in self.food_items:
            if i.food_id == id:
                i.name = input('Enter the new food name :')
                i.food_price = float(input('Enter the new food price : '))
                i.category = input('Enter the new food catagory : ')
                print('Food item details updated successfully !....')

#DELETE OPERATION:
    def delete_food(self):
         print('***** DELETE THE FOOD ITEM *****')
         id = int(input('Enter the Food ID to delete : '))
         for i in self.food_items:
            if i.food_id == id:
                self.food_items.remove(i)
                print('FOOD ITEM DELETED SUCCESSFULLY !...')

#SEARCH FOOD ITEM:
    def search_food(self):
         print('****** SEARCH FOOD ITEM ******')
         food_name = input('Enter the food item name to search!...')
         for i in self.food_items:
            if i.name.lower() == food_name.lower():
                i.display()
                i.display_category()
            else:
                print('No Food item available with this name')

#SEARCH BY FOOD ITEM CATEGORY:
    def search_category(self):
        print('****** SEARCH FOOD CATEGORY ******')
        food_category = input('Enter the food item category to search :')
        found = False
        for i in self.food_items:
            if i.category.lower() == food_category.lower():
                i.display()
                i.display_category()
                found = True
                print('')
        if found == False:
            print('Category not found')
            print('')
#number of food iteams
    def food_iteam_count(self):
        print('food iteam count=',len(self.food_items))


#EXPENSIVE FOOD ITEAM
    def expensive_item(self):
        print('**********EXPENSIVE FOOD ITEM*********')
        if len(self.food_items)==0:
            print('NO FOOD AVAILABLE')
            return
        costly_items=self.food_items[0]
        for i in self.food_items:
            if i.food_price>costly_items.food_price:
                costly_items=i
        costly_items.display()
        costly_items.display_category()
        print('---------------------------------------')
#total cost of all food iteams
    def total_investment(self):
        print('***************TOTAL INVESTMENT ON FOOD ITEAMS***********')
        budget=0
        for i in self.food_items:
            budget+=i.food_price
        print('TOTAL FOOD value=',budget)
        print('--------------------------')    
#ADD TO CART and TOTAL CART
    def add_to_cart(self):
       print('******** ADD TO CART ********')
       while True:
          id = int(input('Enter food ID(0 to finish):'))
          if id == 0:
             break
          for i in self.food_items:
            if i.food_id==id:
               self.cart=self.cart+[i]
               print('Food added successfully!')
               break
          else:
             print('Food item not found')
       print('******** DISPLAY CART ********')
       total =0
       for i in self.cart:
         print('Food Name:',i.name)
         print('Food Price:',i.food_price)
         total += i.food_price
       print('TOTAL CART PRICE:',total)

#PYMENT DONE
    def payment(self):
      if len(self.cart) == 0:
         print("Cart is Empty")
         return
      total_price =sum(i.food_price for i in self.cart)
      print('TOTAL AMOUNT:',total_price)
      amount=float(input('enetr the amount:'))
      if amount == total_price:
         self.order_history=self.order_history+[self.cart.copy()] 
         print("YOUR PAYMENT HAS BEEN COMPLETED SUCCESSFULY!..")
         self.cart.clear()
      else:
         print("Invalid Amount")   
#RECENT ORDER FUNCTION
    def recent_order(self):
        print('********RECENT ORDER*************')
        if len(self.order_history)==0:
            print('NO RECENT ORDER')
        else:
            for order in self.order_history:
                for food in order:
                    print('FOOD ID:',food.food_id)
                    print('FOOD NAME:',food.name)
                    print('FOOD PRICE:',food.food_price)
                    print('---------------------')
        
restaurant = Restaurant()

while True:
    print('******* RESTAURANT MANANAGEMENT SYSTEM *******')
    print('1. ADD FOOD ITEM')
    print('2. FOOD ITEM LIST')
    print('3. UPDATE FOOD  ITEM')
    print('4. DELETE FOOD ITEM')
    print('5. SEARCH FOOD')
    print('6. SEARCH FOOD CATEGORY')
    print('7. FOOD ITEAM COUNT')
    print('8. EXPENSIVE ITEM')
    print('9. TOTAL INVESTMENT OF FOOD ITEAM')
    print('10.ADD TO CART ON FOOD ITEM')
    print('11.PYAMENT PROCESES')
    print('12.RECENT ORDER')
    print('13. EXIT')

    choice = int(input('Enter the choice:'))

    if choice == 1:
        restaurant.add_food()
    elif choice == 2:
        restaurant.read_food()
    elif choice == 3:
        restaurant.update_food()
    elif choice == 4:
        restaurant.delete_food()
    elif choice == 5:
        restaurant.search_food()
    elif choice == 6:
        restaurant.search_category()  
    elif choice == 7:
        restaurant.food_iteam_count()  
    elif choice == 8:
        restaurant.expensive_item() 
    elif choice==9:
        restaurant.total_investment() 
    elif choice == 10:
        restaurant.add_to_cart()
    elif choice == 11:
        restaurant.payment()
    elif choice == 12:
        restaurant.recent_order()
    elif choice == 13:
        print('Thank You!...')
        break
    else:
        print('Invalid Choice')
