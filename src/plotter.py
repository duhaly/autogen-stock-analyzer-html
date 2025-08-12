import matplotlib.pyplot as plt
import os
def plot_price_with_indicators(df, ticker, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10,6))
    ax.plot(df['Date'], df['Close'], label='Close')
    if 'MA20' in df.columns:
        ax.plot(df['Date'], df['MA20'], label='MA20')
    if 'MA50' in df.columns:
        ax.plot(df['Date'], df['MA50'], label='MA50')
    ax.set_title(f'{ticker} Price & MA')
    ax.legend()
    plt.xticks(rotation=20)
    img_path = os.path.join(out_dir, f'{ticker}_price.png')
    fig.tight_layout()
    fig.savefig(img_path, dpi=150)
    plt.close(fig)
    # MACD
    fig, ax = plt.subplots(nrows=2, ncols=1, figsize=(10,6), gridspec_kw={'height_ratios': [3,1]})
    ax[0].plot(df['Date'], df['Close'], label='Close')
    if 'MA20' in df.columns:
        ax[0].plot(df['Date'], df['MA20'], label='MA20')
    ax[0].legend()
    ax[1].bar(df['Date'], df['MACD'] - df['MACD_SIGNAL'])
    ax[1].set_title('MACD Histogram')
    fig.tight_layout()
    macd_path = os.path.join(out_dir, f'{ticker}_macd.png')
    fig.savefig(macd_path, dpi=150)
    plt.close(fig)
    return [img_path, macd_path]
