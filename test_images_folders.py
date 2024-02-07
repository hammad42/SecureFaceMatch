import os
files=os.listdir(r"E:\study\thesis\Practical_data\workspace\SecureFaceMatch\images_databases\processed_zone")
root_folder="E:/study/thesis/Practical_data/workspace/SecureFaceMatch/test_images"
for file in files:
    os.mkdir(root_folder+"/"+file)