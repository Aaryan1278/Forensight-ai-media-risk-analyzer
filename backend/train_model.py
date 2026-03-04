import os
import sys
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader
import timm

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

train_dir = "../dataset/train"
val_dir = "../dataset/val"

if not os.path.isdir(train_dir) or not os.listdir(train_dir):
    print(f"Training directory '{train_dir}' is empty or missing. Please add training images and retry.")
    sys.exit(1)

if not os.path.isdir(val_dir) or not os.listdir(val_dir):
    print(f"Validation directory '{val_dir}' is empty or missing. Please add validation images and retry.")
    sys.exit(1)

train_data = datasets.ImageFolder(train_dir, transform=transform)
val_data = datasets.ImageFolder(val_dir, transform=transform)

train_loader = DataLoader(train_data, batch_size=32, shuffle=True)

model = timm.create_model("efficientnet_b0", pretrained=True, num_classes=2)
model.to(device)

criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.0001)

for epoch in range(5):
    model.train()
    total_loss = 0

    for images, labels in train_loader:
        images, labels = images.to(device), labels.to(device)

        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, labels)
        loss.backward()
        optimizer.step()

        total_loss += loss.item()

    print(f"Epoch {epoch+1}, Training Loss: {total_loss:.4f}")

    # validation pass to check accuracy
    model.eval()
    correct = 0
    total = 0
    with torch.no_grad():
        for images, labels in val_data:
            imgs = transforms.functional.resize(images, (224,224)).unsqueeze(0).to(device)
            outputs = model(imgs)
            _, predicted = torch.max(outputs, 1)
            correct += (predicted.cpu() == labels).sum().item()
            total += 1
    if total > 0:
        acc = 100 * correct / total
        print(f"Epoch {epoch+1}, Validation accuracy: {acc:.2f}%")
    else:
        print(f"Epoch {epoch+1}, No validation samples to evaluate.")

os.makedirs(os.path.dirname("../model/forensight_model.pth"), exist_ok=True)

torch.save(model.state_dict(), "../model/forensight_model.pth")
print("Model Saved Successfully to ../model/forensight_model.pth")