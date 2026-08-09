# -*- coding: utf-8 -*-
"""
برنامج بسيط لإدارة مكتبة عناصر (إضافة / عرض / بحث / حذف)
"""

library = []


def add_item():
    """دالة إضافة عنصر جديد"""
    name = input('ادخل اسم العنصر: ')
    library.append(name)
    print('تمت الإضافة بنجاح')


def show_items():
    """دالة عرض جميع العناصر"""
    if len(library) == 0:
        print('المكتبة فارغة')
    else:
        for item in library:
            print(item)


def search_item():
    """دالة البحث عن عنصر"""
    name = input('ابحث عن: ')
    if name in library:
        print(f'تم العثور على: {name}')
    else:
        print('العنصر غير موجود')


def delete_item():
    """دالة حذف عنصر"""
    name = input('اسم العنصر للحذف: ')
    if name in library:
        library.remove(name)
        print('تم الحذف')
    else:
        print('العنصر غير موجود')


def main():
    while True:
        print('\n--- قائمة المكتبة ---')
        print('1. إضافة عنصر')
        print('2. عرض العناصر')
        print('3. بحث عن عنصر')
        print('4. حذف عنصر')
        print('5. خروج')

        choice = input('اختر رقم العملية: ')

        if choice == '1':
            add_item()
        elif choice == '2':
            show_items()
        elif choice == '3':
            search_item()
        elif choice == '4':
            delete_item()
        elif choice == '5':
            print('مع السلامة')
            break
        else:
            print('اختيار غير صحيح، حاول مرة أخرى')


if __name__ == '__main__':
    main()
