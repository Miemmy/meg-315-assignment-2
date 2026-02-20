# Steam Carnot Cycle Data Visualization

This Python script generates an exact data visualization of a vapor Carnot Cycle operating between $30 \text{ bar}$ and $0.04 \text{ bar}$ using steam as the working fluid. 

Because the working fluid undergoes phase changes, this script utilizes the `CoolProp` library to access real thermodynamic property data (such as specific volume, entropy, and saturation temperatures) to accurately plot the cycle against the mathematical vapor dome of water.

## Prerequisites

To run this code, you will need Python installed on your system along with the libraries listed in the `requirements.txt` file.

### Installation

Install the required dependencies using `pip`. Open your terminal or command prompt and run:

```bash
pip install -r requirements.txt