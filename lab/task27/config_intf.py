import yaml
from jinja2 import Environment, FileSystemLoader
from pyats.topology import loader

# 1. Load the pyATS testbed and connect to the router
testbed = loader.load('../pyats_testbed.yaml')
device = testbed.devices['csr1000v-1']
device.connect()

# 2. Read the interface variables from the YAML file
with open('interfaces.yaml', 'r') as file:
    data = yaml.safe_load(file)

# 3. Render the Jinja2 template
env = Environment(loader=FileSystemLoader('.'))
template = env.get_template('interface_config.j2')
rendered_config = template.render(data)

# 4. Push the rendered configuration block directly to the device
device.configure(rendered_config)
