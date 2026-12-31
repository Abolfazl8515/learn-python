from tkinter import *
from tkinter import messagebox
from tkinter import ttk
from tkinter.messagebox import showinfo
import tkinter as tk
from db.DBManager import DBManager
from BookModel import Book

class Book_Gui:
    def set_Form_Size(self,form,width,height):
        w = width
        h = height
        ws = self.root.winfo_screenwidth()
        hs = self.root.winfo_screenheight()
        x = (ws/2) - (w/2)
        y = (hs/2) - (h/2)
        form.geometry("%dx%d+%d+%d" %(w,h,x,y))

     #    =====================================================================================     
    def __init__(self,books,formTitle):
        self.books=books
        self.root = Tk()
        self.set_Form_Size(self.root,600,250)
        self.root.title(formTitle)
        self.label_selection = Label(master = self.root,text = ".لطفا عملیات مورد نظر خود را انتخاب کنید")
        self.label_selection.grid(row=0,column=1,columnspan=3,pady=10)
        
        self.button_ShowBooks = Button(master=self.root,text="نمایش کتاب ها",width=20)
        self.button_ShowBooks = Button(
            master=self.root,
            text="نمایش کتاب ها",
            width=20,
            command=self.show_Books
        )
        self.button_ShowBooks.grid(row=1,column=1,padx=10,pady=15)
        
        self.button_AddBooks = Button(master=self.root,text="درج کتاب در دیتابیس",width=20)
        self.button_AddBooks.grid(row=1,column=3,padx=10,pady=15)
        self.button_AddBooks.bind("<Button>",lambda event: self.add_book(event))
        self.button_DeleteBooks = Button(
    self.root,
    text="حذف کتاب",
    width=20,
    command=self.delete_book
)
        self.button_DeleteBooks.grid(row=2, column=1, pady=10)

        self.button_SearchBooks = Button(
            self.root,
            text="جستجوی کتاب",
            width=20,
            command=self.search_book
        )
        self.button_SearchBooks.grid(row=2, column=3, pady=10)
        
        self.root.columnconfigure(2,weight=2)
        self.root.mainloop()

       
        
    
   #    =====================================================================================    
    def show_Books(self, event=None):
        db = DBManager()
        books = db.showBooks()
        print(books)

        win = Toplevel(self.root)
        win.title("لیست کتاب های کتابخانه")
        self.set_Form_Size(win, 1000, 350)

        tree = ttk.Treeview(
            win,
            columns=("bookCode", "bookTitle", "author", "publisher"),
            show="headings",
            height=10
        )

        tree.heading("bookCode", text="کد")
        tree.heading("bookTitle", text="عنوان")
        tree.heading("author", text="نویسنده")
        tree.heading("publisher", text="ناشر")

        tree.column("bookCode", anchor=CENTER, width=200)
        tree.column("bookTitle", anchor=CENTER, width=250)
        tree.column("author", anchor=CENTER, width=200)
        tree.column("publisher", anchor=CENTER, width=200)

        tree.grid(row=0, column=0, padx=10, pady=10)

        if books:
            for book in books:
                tree.insert(
                    "",
                    "end",
                    values=(
                        book.bookCode,
                        book.bookTitle,
                        book.author,
                        book.publisher
                    )
                )
        else:
            Label(
                win,
                text="هنوز کتابی درج نشده است"
            ).grid(row=1, column=0)

        label1 = Label(win, text="")
        label1.grid(row=2, column=0)

        def item_selected(event):
            selected = tree.selection()

            if selected:
                item = tree.item(selected[0])
                record = item["values"]
                label1.config(text=" - ".join(map(str, record)), fg="green")

        tree.bind("<<TreeviewSelect>>", item_selected)
        
        
    #    ===================================================================================== 
    def add_book(self,event):
        win = Toplevel(self.root)
        win.title("درج کتاب")
        self.set_Form_Size(win,300,200)
        
        label1=Label(master=win,text="کد",width=10)
        label1.grid(row=0,column=0,pady=4)
        entCode=Entry(master=win)
        entCode.grid(row=0,column=1,pady=4)


        label2=Label(master=win,text="عنوان",width=10)
        label2.grid(row=1,column=0,pady=4)
        entTitle=Entry(master=win)
        entTitle.grid(row=1,column=1,pady=4)

        label2=Label(master=win,text="نویسنده",width=10)
        label2.grid(row=2,column=0,pady=4)
        entAuthor=Entry(master=win)
        entAuthor.grid(row=2,column=1,pady=4)

        label2=Label(master=win,text="ناشر",width=10)
        label2.grid(row=3,column=0,pady=4)
        entPublisher=Entry(master=win)
        entPublisher.grid(row=3,column=1,pady=4)

        btnRgister=Button(master=win,text="درج کتاب در دیتابیس",width=20)
        btnRgister.grid(row=5,column=1,columnspan=2)
        btnRgister.bind("<Button>",lambda event:self.insert_book(event,entCode.get(),entTitle.get(),entAuthor.get(),entPublisher.get()))
        
        
        win.mainloop()
        
        
    @staticmethod   
    def insert_book(event,code,title,author,publisher):
        book=Book(code,title,author,publisher)
        try:
            db=DBManager()
            db.submitBook(book)
            messagebox.showinfo('درج','درج با موفقیت انجام شد')   
        except:
            messagebox.showerror('خطا','خطا در عمل درج')   

    def delete_book(self,event):
        win = Toplevel(self.root)
        win.title("حذف کتاب")
        self.set_Form_Size(win, 300, 150)

        Label(win, text="کد کتاب:").grid(
            row=0, column=0, padx=10, pady=15
        )

        entCode = Entry(win)
        entCode.grid(row=0, column=1, padx=10)

        def delete():
            code = entCode.get().strip()

            if not code:
                messagebox.showwarning(
                    "هشدار", "کد کتاب را وارد کنید"
                )
                return

            if not messagebox.askyesno(
                "تأیید حذف",
                "آیا از حذف این کتاب مطمئن هستید؟"
            ):
                return

            db = DBManager()
            result = db.deleteBook(code)

            if result is None:
                messagebox.showerror("خطا", "حذف کتاب ناموفق بود")
            elif result > 0:
                messagebox.showinfo("موفقیت", "کتاب حذف شد")
                win.destroy()
            else:
                messagebox.showwarning(
                    "یافت نشد", "کتابی با این کد وجود ندارد"
                )

        Button(
            win,
            text="حذف کتاب",
            command=delete
        ).grid(row=1, column=1, pady=10)


    def search_book(self):
        win = Toplevel(self.root)
        win.title("جستجوی کتاب")
        self.set_Form_Size(win, 1000, 400)

        Label(win, text="عبارت جستجو:").pack(pady=5)

        entSearch = Entry(win, width=40)
        entSearch.pack(pady=5)

        tree = ttk.Treeview(
            win,
            columns=("code", "title", "author", "publisher"),
            show="headings"
        )

        tree.heading("code", text="کد")
        tree.heading("title", text="عنوان")
        tree.heading("author", text="نویسنده")
        tree.heading("publisher", text="ناشر")

        tree.pack(fill="both", expand=True, padx=10, pady=10)

        def search():
            keyword = entSearch.get().strip()

            if not keyword:
                messagebox.showwarning(
                    "هشدار", "عبارت جستجو را وارد کنید"
                )
                return

            tree.delete(*tree.get_children())

            db = DBManager()
            books = db.searchBooks(keyword)

            if books is None:
                messagebox.showerror(
                    "خطا", "جستجو با خطا مواجه شد"
                )
                return

            for book in books:
                tree.insert(
                    "",
                    "end",
                    values=(
                        book.bookCode,
                        book.bookTitle,
                        book.author,
                        book.publisher
                    )
                )

            if not books:
                messagebox.showinfo(
                    "نتیجه", "کتابی پیدا نشد"
                )

        Button(
            win,
            text="جستجو",
            command=search
        ).pack(pady=5)
