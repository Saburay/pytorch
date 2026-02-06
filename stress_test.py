import pynvml

pynvml.nvmlInit()
handle = pynvml.nvmlDeviceGetHandleByIndex(0)

pcie_gen = pynvml.nvmlDeviceGetCurrPcieLinkGeneration(handle)
pcie_width = pynvml.nvmlDeviceGetCurrPcieLinkWidth(handle)

print(f'PCIe Gen: {pcie_gen}.0')
print(f'PCIe Width: x{pcie_width}')

if pcie_width == 4:
    print("\n⚠️ ВНИМАНИЕ: Карта работает в режиме x4 (медленно!)")
    print("   Должно быть x16 для максимальной скорости")
elif pcie_width == 16:
    print("\n✅ Отлично: Карта работает в полном режиме x16")