shopping_cart = {}

print("欢迎使用购物车系统~")
menu = """
##########购物车系统##########
#        1.添加购物车        #
#        2.修改购物车        #
#        3.删除购物车        #
#        4.查询购物车        #
#        5.退出购物车        #
##########购物车系统##########
"""
print(menu)

while True:
    choice = input("请选择要执行的操作(1-5):")

    match choice:
        case "1":
            goods_name = input("请输入商品名称:")
            goods_price = float(input("请输入商品价格:"))
            goods_num = int(input("请输入商品数量:"))

            if goods_name in shopping_cart:
                print("该商品已存在，请重新选择")
            else:
                shopping_cart[goods_name] = {"price": goods_price, "num": goods_num}
                print("添加商品完毕")
        case "2":
            goods_name = input("请输入要修改的商品名称:")
            if goods_name not in shopping_cart:
                print("商品不存在，无法修改")
                continue

            goods_price = float(input("请输入商品价格:"))
            goods_num = int(input("请输入商品数量:"))
            shopping_cart[goods_name] = {"price": goods_price, "num": goods_num}
            print("商品修改完毕")
        case "3":
            goods_name = input("请输入要删除的商品名称:")

            if goods_name not in shopping_cart:
                print("商品不存在，请重新选择")
                continue
            else:
                del shopping_cart[goods_name]
                print("删除完毕")
        case "4":
            for goods_name in shopping_cart.keys():
                goods_info = shopping_cart[goods_name]
                print(f"商品名称:{goods_name},商品价格:{goods_info['price']},商品数量:{goods_info['num']}")
        case "5":
            print("byebye")
            break
        case "6":
            if not shopping_cart:
                print("购物车为空，无法计算总价")
                continue

            total_price = 0  # 总价

            for goods_name, goods_info in shopping_cart.items():
                subtotal = goods_info["price"] * goods_info["num"]
                total_price += subtotal

            print(f"商品总价: {total_price}")

        case _:
            print("非法操作")
