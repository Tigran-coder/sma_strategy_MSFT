import yaml
import pandas as pd
from strategy import load_data, generate_signals, backtest


def load_config(config_file="config.yaml"):
    with open(config_file, 'r') as f:
        return yaml.safe_load(f)


def main():
    config = load_config()

    df = load_data(config['data']['csv_file'], config['data']['time_column'])
    
    entries, exits = generate_signals(df, config['strategy']['sma_short'], 
    config['strategy']['sma_long'])
    

    results = []
    for port_config in config['portfolios']:
        print(f"Testing {port_config['name']}...")
        pf = backtest(df, entries, exits, port_config, config['trading'])
        stats = pf.stats()
        
        results.append({
            'Portfolio': port_config['name'],
            'Total Return %': f"{stats['Total Return [%]']:.2f}",
            'Total Trades': int(stats['Total Trades']),
            'Win Rate %': f"{stats['Win Rate [%]']:.2f}",
            'Max Drawdown %': f"{stats['Max Drawdown [%]']:.2f}",
            'Best Trade %': f"{stats['Best Trade [%]']:.2f}",
            'Worst Trade %': f"{stats['Worst Trade [%]']:.2f}",
            'Total Fees Paid': f"{stats['Total Fees Paid']:.2f}",
        })
    
    results_df = pd.DataFrame(results)
    output_file = config['output']['results_file']
    results_df.to_csv(output_file, index=False)
    
    print(f"\nResults saved to {output_file}")
    print(results_df.to_string(index=False))

if __name__ == "__main__":
    main()