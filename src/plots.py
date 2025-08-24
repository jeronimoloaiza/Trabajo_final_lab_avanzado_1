import matplotlib.pyplot as plt

def plot_pt100(df):
    temp_columns = ['PT100_T1', 'PT100_T2', 'PT100_T3', 'PT100_T4', 'PT100_T5', 'PT100_T6']
    plt.figure(figsize=(12, 6))
    for col in temp_columns:
        plt.plot(df['TIMESTAMP'], df[col], label=col)
    plt.xlabel('Tiempo')
    plt.ylabel('°C')
    plt.title('Temperaturas PT100 Combinadas')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
