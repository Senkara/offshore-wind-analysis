import json
from pathlib import Path


def load_data() -> dict:
    data_path = Path(__file__).resolve().with_name("project_data.json")
    with data_path.open(encoding="utf-8") as data_file:
        return json.load(data_file)


# Türbinlerin toplam kurulu gücünü MW cinsinden hesaplar.
def calculate_installed_capacity(turbine_count, rated_power_mw):
    return turbine_count * rated_power_mw


# Yıllık enerji üretiminden kapasite faktörünü yüzde olarak hesaplar.
def calculate_capacity_factor(annual_energy_gwh, installed_capacity_mw):
    if installed_capacity_mw <= 0:
        return None

    annual_energy_mwh = annual_energy_gwh * 1000
    return annual_energy_mwh / (installed_capacity_mw * 8760) * 100


def build_summary(data):
    def row(name, entry, value_key="value", unit_key="unit"):
        value = entry[value_key]
        status = entry["status"]
        if value is None and not status.startswith("invalid_"):
            status = "missing"
        return {
            "name": name,
            "value": value,
            "unit": entry.get(unit_key),
            "status": status,
            "source": None if value is None else entry["source"],
            "expected_from": entry.get("expected_from") if status == "missing" else None,
        }

    site = data["site"]["selected_cell"]
    turbine = data["turbine"]["reference"]
    energy = data["energy_production"]
    scenario = energy["scenario_inputs"]
    preliminary = energy["team_preliminary_results"]
    foundation = data["foundation"]
    foundation_results = foundation["team_results"]
    port = data["logistics"]["port_options"]
    battery = data["energy_storage"]["team_battery_results"]

    count = scenario["turbine_count"]
    rated_power = turbine["rated_power"]
    net_energy = preliminary["net_farm_aep"]
    installed_capacity = None
    capacity_status = "provisional_tool_calculation"
    if turbine["power_unit"] != "MW":
        capacity_status = "invalid_turbine_power_unit"
    elif count is not None and rated_power is not None:
        installed_capacity = calculate_installed_capacity(count, rated_power)

    net_capacity_factor = None
    factor_status = "provisional_tool_calculation"
    if capacity_status == "invalid_turbine_power_unit":
        factor_status = capacity_status
    elif preliminary["aep_unit"] != "GWh/year":
        factor_status = "invalid_energy_unit"
    elif preliminary["capacity_unit"] != "MW":
        factor_status = "invalid_preliminary_power_unit"
    elif installed_capacity is not None and installed_capacity <= 0:
        factor_status = "invalid_nonpositive_capacity"
    elif scenario["scenario"] != preliminary["scenario"]:
        factor_status = "invalid_scenario_name"
    elif installed_capacity is not None and preliminary["installed_capacity"] is not None:
        if installed_capacity != preliminary["installed_capacity"]:
            factor_status = "invalid_scenario_capacity"
        elif net_energy is not None:
            net_capacity_factor = calculate_capacity_factor(net_energy, installed_capacity)

    capacity_result = {
        "value": installed_capacity,
        "unit": "MW",
        "status": capacity_status,
        "source": "Python aracı",
        "expected_from": "Ece / Bora Aybars",
    }
    factor_result = {
        "value": net_capacity_factor,
        "unit": "%",
        "status": factor_status,
        "source": "Python aracı",
        "expected_from": "Ece / Bora Aybars",
    }

    return [
        row("Seçilen saha", site, "name", None),
        row("Referans türbin", turbine, "model"),
        row("Nominal türbin gücü", turbine, "rated_power", "power_unit"),
        row("Geçici türbin sayısı", scenario, "turbine_count", "turbine_count_unit"),
        row("Hesaplanan kurulu güç", capacity_result),
        row("Ön brüt yıllık çiftlik üretimi", preliminary, "gross_farm_aep", "aep_unit"),
        row("Ön net yıllık çiftlik üretimi", preliminary, "net_farm_aep", "aep_unit"),
        row("Ece’nin brüt kapasite faktörü", preliminary, "gross_capacity_factor", "capacity_factor_unit"),
        row("Ece’nin net kapasite faktörü", preliminary, "net_capacity_factor", "capacity_factor_unit"),
        row("Hesaplanan net kapasite faktörü", factor_result),
        row("Nihai türbin sayısı", energy["approved_turbine_count"]),
        row("Nihai brüt yıllık çiftlik üretimi", energy["final_farm_gross_aep"]),
        row("Nihai net yıllık çiftlik üretimi", energy["final_farm_net_aep"]),
        row("Nihai brüt kapasite faktörü", energy["final_gross_capacity_factor"]),
        row("Nihai net kapasite faktörü", energy["final_net_capacity_factor"]),
        row("Geçici temel tipi", foundation["working_concept"]),
        row("Nihai temel tipi", foundation_results, "foundation_type"),
        row("Temel momenti", foundation_results, "seabed_moment", "moment_unit"),
        row("Eğilme gerilmesi", foundation_results, "bending_stress", "stress_unit"),
        row("Liman tercihi", port, "preferred_port"),
        row("LCOE", data["cost"]["team_lcoe"]),
        row("Batarya gücü", battery, "discharge_power", "power_unit"),
        row("Batarya kullanılabilir enerjisi", battery, "usable_energy", "energy_unit"),
    ]


def main():
    summary = build_summary(load_data())
    status_labels = {
        "confirmed": "Kesin",
        "published_reference": "Referans",
        "provisional": "Geçici",
        "team_preliminary_calculation": "Geçici · Ece",
        "provisional_tool_calculation": "Geçici · Araç",
        "missing": "Eksik",
    }

    calculation_messages = {
        "invalid_turbine_power_unit": "Türbin gücü MW olmalı",
        "invalid_energy_unit": "Yıllık üretim GWh/year olmalı",
        "invalid_preliminary_power_unit": "Ön sonuçtaki kurulu güç MW olmalı",
        "invalid_nonpositive_capacity": "Kurulu güç pozitif olmalı",
        "invalid_scenario_name": "Senaryo adları uyuşmuyor",
        "invalid_scenario_capacity": "Kurulu güç ön sonuçla uyuşmuyor",
    }

    print(f"{'Veri':<34} | {'Değer':<42} | {'Birim':<8} | {'Durum':<14} | Beklenen kişi")
    print("-" * 123)
    for result in summary:
        value = result["value"]
        reason = calculation_messages.get(result["status"])
        if reason:
            value = reason
        elif value is None:
            value = "Veri bekleniyor"
        elif result["source"] == "Python aracı" and result["unit"] == "%":
            value = f"{value:.2f}"

        unit = result["unit"] or "—"
        status = "Hesaplanmadı" if reason else status_labels.get(result["status"], result["status"])
        expected_from = result["expected_from"] or "—"
        print(f"{result['name']:<34} | {value!s:<42} | {unit:<8} | {status:<14} | {expected_from}")


if __name__ == "__main__":
    main()
