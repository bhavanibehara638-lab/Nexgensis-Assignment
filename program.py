import json
import math

def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])*2 + (p1[1] - p2[1])*2)


def run_simulator(json_file="base_case.json", output_file="report.json"):
    with open(json_file, "r") as f:
        data = json.load(f)

    warehouses = {w["id"]: w["location"] for w in data["warehouses"]}
    agents = {a["id"]: a["location"] for a in data["agents"]}
    packages = [
        {
            "id": p["id"],
            "warehouse": p["warehouse_id"],
            "destination": p["destination"]
        }
        for p in data["packages"]
    ]

    report = {}
    for a in agents:
        report[a] = {
            "packages_delivered": 0,
            "total_distance": 0.0,
            "efficiency": 0.0
        }

    assignments = {}

    for pkg in packages:
        wh_loc = warehouses[pkg["warehouse"]]

        nearest_agent = None
        min_dist = float("inf")

        for agent_id, agent_loc in agents.items():
            d = distance(agent_loc, wh_loc)
            if d < min_dist:
                min_dist = d
                nearest_agent = agent_id

        assignments[pkg["id"]] = nearest_agent

    for pkg in packages:
        agent_id = assignments[pkg["id"]]
        agent_loc = agents[agent_id]
        wh_loc = warehouses[pkg["warehouse"]]
        dest_loc = pkg["destination"]

        d1 = distance(agent_loc, wh_loc)
        d2 = distance(wh_loc, dest_loc)
        total = d1 + d2

        report[agent_id]["packages_delivered"] += 1
        report[agent_id]["total_distance"] += total

    for agent_id in report:
        pd = report[agent_id]["packages_delivered"]
        report[agent_id]["efficiency"] = pd
        report[agent_id]["total_distance"] = round(report[agent_id]["total_distance"], 2)

    best_agent = sorted(
        report.items(),
        key=lambda x: (-x[1]["packages_delivered"], x[0])
    )[0][0]

    report["best_agent"] = best_agent

    with open(output_file, "w") as f:
        json.dump(report, f, indent=4)

    print("Simulation complete. Report saved to", output_file)


if _name_ == "_main_":
    run_simulator("base_case.json", "report.json")
