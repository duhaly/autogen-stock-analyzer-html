import os, datetime, json
from utils import fetch_stock_data, compute_indicators, summary_metrics
from plotter import plot_price_with_indicators
from jinja2 import Template
def generate_report(tickers):
    results = []
    ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
    out_dir = os.path.join('reports', f'report_{ts}')
    img_dir = os.path.join(out_dir, 'images')
    os.makedirs(img_dir, exist_ok=True)
    for t in tickers:
        try:
            df = fetch_stock_data(t)
            if df.empty:
                print('No data for', t)
                continue
            df = compute_indicators(df)
            imgs = plot_price_with_indicators(df, t, img_dir)
            metrics = summary_metrics(df)
            # convert paths for HTML relative embedding
            rel_imgs = [os.path.join('images', os.path.basename(p)) for p in imgs]
            results.append({'ticker': t, 'metrics': metrics, 'images': rel_imgs})
        except Exception as e:
            print('error for', t, e)
    # render html
    tpl = open(os.path.join(os.path.dirname(__file__), 'report_template.html'), 'r', encoding='utf-8').read()
    html = Template(tpl).render(results=results, timestamp=ts)
    html_path = os.path.join(out_dir, f'report_{ts}.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html)
    print('Report generated:', html_path)
    return html_path

if __name__ == '__main__':
    s = input('Enter tickers separated by comma (e.g., AAPL,MSFT,TSLA): ')
    tickers = [x.strip() for x in s.split(',') if x.strip()]
    if not tickers:
        tickers = ['AAPL']
    generate_report(tickers)
