<#
.SYNOPSIS
PowerShell runner for standalone skill repository dgt-icp-general-news-license.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/dgt-icp-general-news-license'
)

$ErrorActionPreference = 'Stop'
$SkillId = '088'
$SkillSlug = 'dgt-icp-general-news-license'
$RepoUrl = 'https://github.com/vbc-official/dgt-icp-general-news-license.git'

$RequiredInputs = @(
    @{ Field = 'Hồ sơ pháp nhân & ngành nghề'; Detail = 'ĐKKD có ngành nghề phù hợp (cổng thông tin, thiết lập trang thông tin điện tử) hoặc quyết định thành lập tổ chức.' },
    @{ Field = 'Hồ sơ nhân sự chịu trách nhiệm'; Detail = 'Bằng đại học, sơ yếu lý lịch, hợp đồng lao động của người đứng đầu chịu trách nhiệm quản lý nội dung và bộ phận kỹ thuật.' },
    @{ Field = 'Tên miền & Hạ tầng máy chủ'; Detail = 'Xác nhận sở hữu tên miền .vn (hoặc tên miền quốc tế hợp lệ theo quy định) còn hạn tối thiểu 6 tháng, hợp đồng thuê máy chủ đặt tại Việt Nam.' },
    @{ Field = 'Văn bản chấp thuận nguồn tin'; Detail = 'Hợp đồng hoặc văn bản chấp thuận của các cơ quan báo chí cho phép trích dẫn lại tin, bài.' }
)
$Checklist = @(
    'Đơn đề nghị cấp phép và Đề án thiết lập Trang thông tin điện tử tổng hợp theo NĐ 147/2024/NĐ-CP.',
    'Bộ hồ sơ nhân sự (người chịu trách nhiệm nội dung + nhân sự kỹ thuật) kèm bằng cấp và hợp đồng lao động.',
    'Bản sao thỏa thuận nguồn tin báo chí, xác nhận tên miền và hợp đồng thuê máy chủ tại Việt Nam.',
    'Quy trình kiểm duyệt nội dung và hướng dẫn hiển thị thông tin giấy phép ở chân trang.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thủ tục xin Giấy phép Trang thông tin điện tử tổng hợp (ICP)'
            Category = 'TMĐT, Nền tảng số & Bảo vệ Dữ liệu Cá nhân'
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
