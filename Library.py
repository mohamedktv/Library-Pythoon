book=[]
wishlist=[]
book1=input('Enter the name of a book you own : ')
book2=input('Enter the name of another book [or press Enter to skip] : ')
book.append(book1)
book.append(book2)
if book2=='':
 print(f'''Ok thank you for your time
  there is your library {book}''')
else:
  book3=input(f'''Ok thats your library {book}
  Enter the name of a book you wish to have in future
  or press Enter to skip : ''')
  wishlist.append(book3)
  if book3=='':
    print(f'''ok thats your wishlist
    thats your library {wishlist}
    and thats your {book}''')
  else:
    book4=input(f'''ok thats your wishlist
    thats your library {wishlist}
    and thats your {book}
    Enter the name of another book you wish or press Enter to skip : ''')
    wishlist.append(book4)
    if book4=='':
      print(f'''ok thats your wishlist
      thats your libraty {wishlist}
      and thats your {book}''')
     # book transfer from wishtlst to library
    else:
      book5=input('''Enter the name of a book from your wishlist
      that you  have right now or press Enter to skip : ''')
      if book5 in wishlist:
       wishlist.remove(book5)
       book.append(book5)
       book6=input(f'''OK thats your library {book}
       thats your whishlist{wishlist}
       Enter the name of a book from your library you wanna to donate :''')
       if book6 in book:
         book.remove(book6)
         print(f'''ok thats your library {book}
         thats your whislist {wishlist}''')
       else:
         print(f'''OK thats your library {book}
       thats your whishlist{wishlist}''')
      elif book5=='':
        print(f'''OK thats your library {book}
               thats your whishlist {wishlist}''')
      else:
        print('Invalid Answer')
        
