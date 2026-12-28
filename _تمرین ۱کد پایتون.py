# Exercise 1 - Chapter 14
# SONET/SDH Layer Architecture

network = ["TM1", "Repeater1", "Repeater2", "ADM1", "TM2"]

def calculate_layers(network):
    # One Section between each pair of adjacent devices
    sections = len(network) - 1

    # A Line extends between adjacent multiplexing devices
    mux_positions = [
        i for i, device in enumerate(network)
        if device.startswith("TM") or device.startswith("ADM")
    ]
    lines = len(mux_positions) - 1

    # One end-to-end Path between the terminal multiplexers
    paths = 1 if (
        network[0].startswith("TM") and network[-1].startswith("TM")
    ) else 0

    return sections, lines, paths

sections, lines, paths = calculate_layers(network)

print("SONET/SDH Network:", " -> ".join(network))
print("Total Sections:", sections)
print("Total Lines:", lines)
print("Total Paths:", paths)
