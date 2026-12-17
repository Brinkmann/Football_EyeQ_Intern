"""Export the review skill with its permitted references, without evaluation cases."""
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

HERE = Path(__file__).resolve().parent
SKILL = HERE / "football-eyeq-review"
STANDARDS = HERE.parent / "01 Review Standards"
SOURCES = HERE.parents[2] / "02 Research and References"
MATERIALS = SOURCES / "Materials from Oliver"
ARCHIVE = SOURCES / "Website Drill Catalogue" / "Plastic Cones"


def build(destination):
    files = {
        SKILL / "SKILL.md": "SKILL.md",
        SKILL / "agents/openai.yaml": "agents/openai.yaml",
        ARCHIVE: "references/Plastic Cones",
    }
    for source in (
        SKILL / "references/Review Workflow.md",
        SKILL / "references/Review Report Template.md",
        STANDARDS / "Drill Review Rubric v0.2.md",
        STANDARDS / "Severity and Decision Rules.md",
        HERE.parent / "03 Defect Library/Defect Taxonomy.md",
        MATERIALS / "03_Football_EyeQ_Plastic_Drill_Generation_Standards_v1.1.md",
        MATERIALS / "02_Scanning_Drill_Generator_Project_Instructions.md",
    ):
        files[source] = "references/" + source.name

    catalogue = sorted(ARCHIVE.glob("*/*.md"))
    if sorted(p.name.split(" - ")[0] for p in catalogue) != [f"{i:03}" for i in range(1, 40)]:
        raise ValueError("Expected the agreed 39 Plastic Cones entries")
    for source in catalogue:
        files[source] = files[ARCHIVE] + "/" + source.relative_to(ARCHIVE).as_posix()

    contents = {}
    for source, target in files.items():
        if source == ARCHIVE:
            continue
        data = source.read_bytes()
        if source in (SKILL / "SKILL.md", STANDARDS / "Drill Review Rubric v0.2.md"):
            def relocate(match):
                linked = (source.parent / match[1]).resolve()
                relative = Path(files[linked]).relative_to(Path(target).parent)
                return "](<" + relative.as_posix() + ">)"

            data = re.sub(r"\]\(<([^>]+)>\)", relocate, data.decode()).encode()
        contents[SKILL.name + "/" + target] = data

    with ZipFile(destination, "x", compression=ZIP_DEFLATED) as bundle:
        for name, data in contents.items():
            bundle.writestr(name, data)


if __name__ == "__main__":
    output = HERE / "football-eyeq-review.zip"
    build(output)
    print(output)
