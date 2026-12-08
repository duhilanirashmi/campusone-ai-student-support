from mcp.server.fastmcp import FastMCP

mcp = FastMCP('CampusOne Sample Resources')

@mcp.tool()
def lookup_academic_resources() -> str:
    """Return illustrative academic preparation resources, not verified offerings."""
    return 'Sample academic resources: statistics practice, SQL coursework, business analytics and data visualization. Confirm actual offerings with an advisor.'

@mcp.tool()
def lookup_career_skills() -> str:
    """Return illustrative business analyst skills, not live job requirements."""
    return 'Sample career skills: Excel, SQL, Power BI, requirements gathering and stakeholder communication. Compare with actual job descriptions.'

if __name__ == '__main__':
    mcp.run(transport='stdio')
