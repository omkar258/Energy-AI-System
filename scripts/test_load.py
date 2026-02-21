from agents.data_agent import DataAgent

if __name__ == '__main__':
    agent = DataAgent()
    records = agent.load_energy_consumption_csv('data/energy_consumption.csv')
    print('Loaded', len(records))
    for r in records:
        print(r)
