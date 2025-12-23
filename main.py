import os
import patoolib

def batch_extract(target_path):
    os.chdir(target_path)
    extensions = ('.zip', '.rar', '.7z')
    files = [f for f in os.listdir('.') if f.endswith(extensions)]
    
    for file in files:
       
        folder_name = os.path.splitext(file)[0]
        
        try:
            if not os.path.exists(folder_name):
                os.makedirs(folder_name)
            
            # patool จะเลือกเครื่องมือในเครื่องมาแตกไฟล์ให้อัตโนมัติ
            patoolib.extract_archive(file, outdir=folder_name)
            print(f"Done: {file}")
        except Exception as e:
            print(f"Failed: {file} | Error: {e}")
# example windows path r"E:\test\newfolder"
batch_extract(r"E:\test\newfolder")