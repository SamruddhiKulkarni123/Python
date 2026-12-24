import hashlib
import os
import sys
import schedule
import time
import smtplib
from email.message import EmailMessage

def CalculateCheckSum(FileName):
    fobj = open(FileName,"rb")
    
    hobj = hashlib.md5()

    Buffer = fobj.read(1024)

    while(len(Buffer) > 0):
        hobj.update(Buffer)
        Buffer = fobj.read(1024)

    fobj.close()

    return hobj.hexdigest()

def FindDuplicate(DirectoryName = "Marvellous"):
    Ret =  False
    Ret = os.path.exists(DirectoryName)

    if (Ret == False):
        print("There is no such directory")
        return 
    
    Ret = os.path.isdir(DirectoryName)

    if(Ret == False):
        print("It is not directory")
        return
    
    Duplicate = {}
    
    for FolderName ,SubFolderName ,FileName in os.walk(DirectoryName):
        for fName in FileName:
            fName = os.path.join(FolderName,fName)
            CheckSum = CalculateCheckSum(fName)

            if CheckSum in Duplicate:
               Duplicate[CheckSum].append(fName)
            else:
                Duplicate[CheckSum] = [fName]

    return Duplicate        

def SendMail(LogFileName):

    sender_email = "youremail@gmail.com"
    app_password = "yourpassword"
    receiver_email = "receiveremail@gmail.com"
    subject = "Log Report of Duplicate File Cleaner Script"

    msg = EmailMessage()

    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg["subject"] = subject

    fobj = open(LogFileName,"rb")
    msg.add_attachment(fobj.read(), maintype = "application", subtype = "octet-stream", filename = LogFileName)
    fobj.close()

    smtp = smtplib.SMTP_SSL("smtp.gmail.com", 465)
    smtp.login(sender_email,app_password)
    smtp.send_message(msg)

    smtp.quit()


def DeleteDuplicate(Path):

    Border = "-" * 50

    MyDict = FindDuplicate(Path)

    if MyDict is None:
        return

    timestamp = time.ctime()

    LogFileName = "DuplicateCleaner%s.log" %(timestamp)
    LogFileName = LogFileName.replace(" ","_")
    LogFileName = LogFileName.replace(":","_")

    fobj = open(LogFileName,"w")

    fobj.write(Border+"\n")
    fobj.write("This log file is created by automation\n")
    fobj.write("This is duplicate file cleaner script\n")
    fobj.write("This log file is created at : "+timestamp+"\n")
    fobj.write(Border+"\n")

    
    Result = list(filter(lambda x : len(x) > 1 , MyDict.values()))
    
    count = 0
    cnt = 0

    for value in Result:
        for subvalue in value:
            count = count + 1
    
            if(count > 1):
                fobj.write("Deleted file :"+subvalue+"\n")
                os.remove(subvalue)
                cnt = cnt + 1

        count = 0
        
    fobj.write("Total deleted file :"+str(cnt)+"\n")
    fobj.write(Border+"\n")

    fobj.close()

    SendMail(LogFileName)
    print("Mail Send Successfully")

def main():

    Border = "-" * 50

    print(Border)
    print("----Duplicate File Cleaner with log automation----")
    print(Border)

    if(len(sys.argv ) != 2):
        print("Invalid Number of Arguments")
        print("Please specify the name of directory")
        return

    schedule.every(1).minute.do(DeleteDuplicate, sys.argv[1])

    while True:
        schedule.run_pending()
        time.sleep(1)
    

if __name__ == "__main__":
    main()        

