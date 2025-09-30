import pandas as pd

class Printer:
    def __init__(self, name, price_per_gram, power_watt, filament_used_kg=0, print_time_hour=0, total_cost=0, total_profit=0):
        self.name = name
        self.price_per_gram = price_per_gram
        self.power_watt = power_watt
        self.filament_used_kg = filament_used_kg
        self.print_time_hour = print_time_hour
        self.total_cost = total_cost
        self.total_profit = total_profit

class PrintJob:
    def __init__(self, printer, filament_grams, print_time_min, extra_costs, error_rate=0.05, profit_rate=0.5):
        self.printer = printer
        self.filament_grams = filament_grams
        self.print_time_min = print_time_min
        self.extra_costs = extra_costs
        self.error_rate = error_rate
        self.profit_rate = profit_rate
        self.electricity_tariff = 3.11  # TL/kWh

    def calculate(self):
        filament_cost = self.filament_grams * self.printer.price_per_gram
        electricity_cost = (self.printer.power_watt * (self.print_time_min / 60) / 1000) * self.electricity_tariff
        error_cost = (filament_cost + electricity_cost + sum(self.extra_costs.values())) * self.error_rate
        subtotal = filament_cost + electricity_cost + sum(self.extra_costs.values()) + error_cost
        profit = subtotal * self.profit_rate
        total = subtotal + profit
        return {
            "Filament Maliyeti (TL)": filament_cost,
            "Elektrik Maliyeti (TL)": electricity_cost,
            "Ek Maliyetler (TL)": sum(self.extra_costs.values()),
            "Hatalı Baskı Maliyeti (TL)": error_cost,
            "Kar (TL)": profit,
            "Toplam (TL)": total
        }

def export_to_excel(jobs, filename="rapor.xlsx"):
    data = []
    for job in jobs:
        cost = job.calculate()
        row = {
            "Yazıcı": job.printer.name,
            "Filament (g)": job.filament_grams,
            "Baskı Süresi (dk)": job.print_time_min,
            **cost
        }
        for k, v in job.extra_costs.items():
            row[f"Ek Maliyet - {k}"] = v
        data.append(row)
    df = pd.DataFrame(data)
    df.to_excel(filename, index=False)
    print(f"Rapor kaydedildi: {filename}")

# Örnek kullanım
ender = Printer("Ender 3 V3SE", price_per_gram=0.3, power_watt=200)
bambu = Printer("Bambu", price_per_gram=0.4, power_watt=250)

jobs = [
    PrintJob(ender, filament_grams=300, print_time_min=180, extra_costs={"mıknatıs": 10, "ip": 2}),
    PrintJob(bambu, filament_grams=100, print_time_min=60, extra_costs={"anahtarlık demiri": 5}),
]

export_to_excel(jobs)