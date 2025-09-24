import string
from timeit import default_timer as timer
from datetime import timedelta


import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader, random_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np


class Perceptron(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super(Perceptron, self).__init__()
        self.hidden = nn.Linear(input_size, hidden_size)
        self.sigmoid = nn.Sigmoid()
        self.output = nn.Linear(hidden_size, output_size)

    def forward(self, x):
        x = x.view(x.size(0), -1) # автоматичне перетворення вхідного зображення на потрібний розмір для моделі
        x = self.hidden(x)
        x = self.sigmoid(x)
        x = self.output(x)
        return x

def load_and_prepare_data():
    print("Завантаження даних...")

    transform = transforms.Compose([
        transforms.Resize((28, 28)),
        transforms.ToTensor(),
    ])

    dataset = datasets.EMNIST(
        root="./data",
        split="letters",
        train=True,
        download=True,
        transform=transform
    )

    test_dataset = datasets.EMNIST(
        root="./data",
        split="letters",
        train=False,
        download=True,
        transform=transform
    )

    # Розділення даних на навчальні, валідаційні та тестові набори
    train_size = int(0.8 * len(dataset))
    val_size = len(dataset) - train_size
    train_dataset, val_dataset = random_split(dataset, [train_size, val_size])

    train_loader = DataLoader(train_dataset, batch_size=128, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=128, shuffle=False)
    test_loader = DataLoader(test_dataset, batch_size=128, shuffle=False)

    return train_loader, val_loader, test_loader


def train_model(model, train_loader, val_loader, device, epochs=10, lr=0.01):
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.SGD(model.parameters(), lr=lr)
    scheduler = torch.optim.lr_scheduler.StepLR(optimizer, step_size=7, gamma=0.1)

    train_losses = []
    train_accuracies = []
    val_accuracies = []

    for epoch in range(epochs):
        model.train()
        running_loss = 0.0
        correct_train = 0
        total_train = 0

        for batch_idx, (data, target) in enumerate(train_loader):
            data, target = data.to(device), target.to(device)

            optimizer.zero_grad()  # обнулення градієнтів
            outputs = model(data) # проходження вперед
            loss = criterion(outputs, target)  # обчислення втрат
            loss.backward() # зворотнє поширення
            optimizer.step()  # оновлення ваг

            running_loss += loss.item() # накопичення втрат
            _, predicted = torch.max(outputs.data, 1) # отримання перебачених міток
            total_train += target.size(0)  # загальна кількість зразків
            correct_train += (predicted == target).sum().item() # кількість правильних передбачень

            if batch_idx % 50 == 0:
                print(f"Епоха {epoch+1}/{epochs} - Набір {batch_idx}/{len(train_loader)} - Втрати: {loss.item():.4f}")

        # Обчислення точності на тренувальному наборі
        train_accuracy = 100 * correct_train / total_train
        train_accuracies.append(train_accuracy)

        # Тестування моделі на тестовому наборі
        epoch_loss = running_loss / len(train_loader)
        train_losses.append(epoch_loss)

        # встановлення моделі в режим оцінки
        model.eval()
        correct_val = 0
        total_val = 0
        with torch.no_grad():
            for X_val, y_val in val_loader:
                X_val, y_val = X_val.to(device), y_val.to(device)
                val_outputs = model(X_val)
                _, preds = torch.max(val_outputs.data, 1)
                total_val += y_val.size(0)
                correct_val += (preds == y_val).sum().item()
        val_accuracy = 100 * correct_val / total_val
        val_accuracies.append(val_accuracy)

        print(f"Епоха {epoch+1}/{epochs} - Втрата: {epoch_loss:.4f} "
              f"- Точність на тренуванні: {train_accuracy:.2f}% "
              f"- Точність на валідації: {val_accuracy:.2f}%")
        print("-"*50)

        scheduler.step()  # оновлення learning rate

    return model



def evaluate_model(model, test_loader, device):
    model.eval()
    preds, true = [], []

    with torch.no_grad():
        for X_test, y_test in test_loader:
            X_test, y_test = X_test.to(device), y_test.to(device)
            outputs = model(X_test)
            batch_preds = torch.argmax(outputs, dim=1)
            preds.extend(batch_preds.cpu().numpy())
            true.extend(y_test.cpu().numpy())

    test_accuracy = accuracy_score(true, preds)
    print(f"\nТочність на тестовому наборі: {test_accuracy:.4f}")
    print("\nЗвіт по класифікації:")
    print(classification_report(true, preds))

    cm = confusion_matrix(true, preds)
    plt.figure(figsize=(12, 10))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=string.ascii_uppercase,
                yticklabels=string.ascii_uppercase)
    plt.xlabel('Передбачені мітки')
    plt.ylabel('Справжні мітки')
    plt.title('Матриця плутанини')
    plt.show()


def show_predictions(model, test_loader, device):
    print("Відображення передбачень моделі...")

    model.eval()
    letters = list(string.ascii_uppercase)
    indices = np.random.choice(len(test_loader.dataset), size=10, replace=False)

    fig, axes = plt.subplots(2, 5, figsize=(18, 8))
    fig.suptitle("Передбачення моделі", fontsize=16)

    with torch.no_grad():
        for i, idx in enumerate(indices):
            image, label = test_loader.dataset[idx]
            image_input = image.unsqueeze(0).to(device)
            output = model(image_input)
            pred_idx = torch.argmax(output, dim=1).item()

            row = i // 5
            col = i % 5

            # image.squeeze() - автоматичне перетворення зображення у потрібні виміри
            axes[row, col].imshow(image.squeeze(), cmap='gray')

            correct = (pred_idx == label)
            color = 'green' if correct else 'red'

            axes[row, col].set_title(
                f"Справжня: {letters[label-1]}\nПередбачена: {letters[pred_idx-1]}",
                color=color
            )
            axes[row, col].axis('off')

    plt.show()



def main():
    print(" -- ПЕРЦЕПТРОН ДЛЯ РОЗПІЗНАВАННЯ ЛІТЕР --")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Використовується: {device}")

    # Завантаження та підготовка даних
    train_loader, val_loader, test_loader = load_and_prepare_data()

    input_size = 28 * 28
    hidden_size = 256
    output_size = 27

    perceptron = Perceptron(input_size, hidden_size, output_size).to(device)

    start_time = timer()
    perceptron = train_model(perceptron, train_loader, val_loader, device, epochs=20, lr=0.1)
    end_time = timer()
    print(f"Час, витрачений на навчання: {timedelta(seconds=end_time - start_time)}")

    # Оцінка моделі на тестовому наборі
    evaluate_model(perceptron, test_loader, device)

    # Відображення передбачень
    show_predictions(perceptron, test_loader, device)

    return perceptron


if __name__ == "__main__":
    model = main()