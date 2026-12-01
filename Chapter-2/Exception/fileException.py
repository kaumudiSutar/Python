class fileHandler:
    def read_file(self):
        try:
            file=open("Nae.txt")
            data=file.read()
            print(data)
        except FileExistsError as e:
            print("exception:",e)
        except FileNotFoundError as e:
            print("exception:",e)
        finally:
            print("Filnally block exicuted")
obj=fileHandler()
obj.read_file()
            
