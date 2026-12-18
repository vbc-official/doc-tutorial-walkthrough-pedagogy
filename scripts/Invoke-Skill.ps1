<#
.SYNOPSIS
PowerShell runner for standalone skill repository doc-tutorial-walkthrough-pedagogy.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/doc-tutorial-walkthrough-pedagogy'
)

$ErrorActionPreference = 'Stop'
$SkillId = '416'
$SkillSlug = 'doc-tutorial-walkthrough-pedagogy'
$RepoUrl = 'https://github.com/vbc-official/doc-tutorial-walkthrough-pedagogy.git'

$RequiredInputs = @(
    @{ Field = 'Learning Goal & Outcome'; Detail = 'What the learner will build and see running by the end of the tutorial.' },
    @{ Field = 'Learner Prerequisites'; Detail = 'Assumed baseline skills, OS/runtime versions, and required accounts or tools.' },
    @{ Field = 'Full Working Code / Steps'; Detail = 'Verified commands, file structure, and code snippets from start to finish.' },
    @{ Field = 'Target Duration'; Detail = 'Estimated completion time (e.g., 15, 30, or 45 minutes).' }
)
$Checklist = @(
    'Complete step-by-step tutorial with Learning Outcome, Prerequisites, Incremental Steps, Checkpoints, and Next Steps.',
    'Every code block labeled with its exact file path and language tag.',
    'Checkpoints included after major steps with expected output.',
    'Full walkthrough tested end-to-end on a clean environment.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Writing Step-by-Step Technical Tutorials That Actually Work'
            Category = 'Technical & Business Writing'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
