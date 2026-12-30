# List of 8 vulnerability dictionaries

from unittest import result


vulns = [
    {"cveID": "CVE-2024-0001", "vendorProject": "Microsoft", "product": "Windows"},
    {"cveID": "CVE-2024-0002", "vendorProject": "Cisco", "product": "IOS"},
    {"cveID": "CVE-2024-0003", "vendorProject": "Microsoft", "product": "Exchange"},
    {"cveID": "CVE-2024-0004", "vendorProject": "Apache", "product": "HTTP Server"},
    {"cveID": "CVE-2024-0005", "vendorProject": "Cisco", "product": "VPN"},
    {"cveID": "CVE-2024-0006", "vendorProject": "Microsoft", "product": "Office"},
    {"cveID": "CVE-2024-0007", "vendorProject": "Apple", "product": "iOS"},
    {"cveID": "CVE-2024-0008", "vendorProject": "Apache", "product": "Tomcat"}
]


# Count vulnerabilities associated with each vendor

def count_by_vendor(vulns):
    counts = {}

    for vuln in vulns:
        vendor = vuln["vendorProject"]
        counts[vendor] = counts.get(vendor, 0) + 1

    return counts


# Get unique vendors

def unique_vendors(vulns):
    vendors = set()

    for vuln in vulns:
        vendors.add(vuln["vendorProject"])

    return vendors


# Find a vulnerability using its CVE ID

def find_by_id(vulns, cve_id):
    for vuln in vulns:
        if vuln["cveID"] == cve_id:
            return vuln

    return None


# Main function

def main():
    counts = count_by_vendor(vulns)

    print("Vendor counts:")

    for vendor, count in sorted(
        counts.items(),
        key=lambda item: item[1],
        reverse=True
    ):
        print(f"{vendor}: {count}")

    print("\nUnique vendors:")
    print(unique_vendors(vulns))

    print("\nSearching for CVE:")
    cve_id = input("Enter CVE ID: ")

    result = find_by_id(vulns, cve_id)

    if result is not None:
        print("Found:", result)
    else:
        print("CVE not found.")


if __name__ == "__main__":
    main()