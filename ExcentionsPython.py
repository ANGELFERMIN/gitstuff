ItemInCart=0

if ItemInCart != 2:
    pass #raise Exception("Product Cart count no matching")
#assert(ItemInCart==2)

try:
    with open('text.txt', 'r') as reader:
        content = reader.readlines()

        with open('text.txt', 'w') as writer:
            for line in reversed(content):
                writer.write(line)
            for line in content:
                print(line)
        print(len(content))

except Exception as e:

    print(e)
