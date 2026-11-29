# Data Sources

## Upstream Repository

- URL: https://github.com/lilyhislop/BlueberryGenomicSelection_USDA-BI
- Full repository size observed during feasibility review: approximately 5.3 GB
- Full repository download: deferred and unnecessary for the first reproduction stage

## Minimal Files Planned

| Purpose | Upstream path | Approximate size |
|---|---|---:|
| Reproduction code | `BIProject/Code/BIProject_rrBLUP_GS_Script_G3SubmissionReproducability.R` | 0.05 MB |
| 2022 phenotypes | `BIProject/Data/OutputtedData/BIProject_2022Pheno_WithParentsandNoOutliers.csv` | 1.26 MB |
| Multi-year phenotypes | `BIProject/Data/OutputtedData/BIProject_LongPhenoType_ByYear.csv` | 1.22 MB |
| Processed SNP dosage | `BIProject/Data/OutputtedData/GenoInfo/BIProject_compiled_variants_v2_Dosage_minDepth64_maxMiss.05_minMinor250.csv` | 15.99 MB |

## Download Status and SHA-256

The four minimal files were downloaded on 2026-11-23. They are stored outside Git.

| Local file | Bytes | SHA-256 |
|---|---:|---|
| `source/author-reproduction.R` | 53,666 | `37BC8786FE01A7FE02DCB8EAF01541C814CDF06E18530F348FA5A039FAD7D02E` |
| `phenotype/BIProject_2022Pheno_WithParentsandNoOutliers.csv` | 1,318,636 | `E4E9514930D1451F8E5743E3913B17CB8F76B482400E1DC2881308D683057C72` |
| `phenotype/BIProject_LongPhenoType_ByYear.csv` | 1,279,341 | `F514AACC2A7C00AF88414A84765FF8B9A3CFA6D0FCFA34612B9A105A8A4995E8` |
| `genotype/BIProject_compiled_variants_v2_Dosage_minDepth64_maxMiss.05_minMinor250.csv` | 16,769,470 | `5A02CC443AB45D3AD96F49EE70689F017BA9A8C604D23FFB4AC435246F80AF0A` |

## Local Storage Plan

```text
D:\science-data\datasets\blueberry-fruit-traits-genomic-prediction\
|- source\
|- phenotype\
`- genotype\
```

Downloaded data must remain outside Git.

## Author Three-Year Diagnostic Outputs

Two small public author outputs were added on 2026-11-26 to audit the three-year split. Review copies are committed under `results/reference`.

| File | SHA-256 |
|---|---|
| `author-3year-10perm-20pct-metrics.csv` | `5B0B0D97E77F46DFC9CD8A4ECB73306D0B6E35D7006CDDC3F69E091190A927BC` |
| `author-3year-design-perm1.csv` | `104BF950BE9A0427BB70CE3C9ECB8FB6BFB3B04CC3FD027B7366F544CC5A2C7E` |
| `author-3year-average-1000perm-metrics.csv` | `1DA34C26EA46F7E02C2F70E81C4C378CA6F0799E7D2288B78FF2B6C8A835B070` |

## Author Acidity Reference Outputs

| File | SHA-256 |
|---|---|
| `author-acidity-within-2022-1000perm-metrics.csv` | `C927C819107348B1925804BEE6BF578172DDEB9B0D66302009720DD9D32C557C` |
| `author-acidity-cross-year-1000perm-metrics.csv` | `38DFA54186C785E33867AAF0E404AC8FD509441B45E63AECB5E7A74F5F10909B` |
| `author-acidity-3year-fixed-1000perm-metrics.csv` | `31930BC3DF5F471E0F71ED75F09067E55B4651921CE45C869C70520503B94981` |
| `author-acidity-3year-average-1000perm-metrics.csv` | `AAD790EDCF2DA6DE89402711301E0FCF9509B5B4B22BC13F6EAD844C430878CB` |
| `author-acidity-3year-design-perm1.csv` | `995AD9900A50C9F598FB713840F9B2D7CADDFBEC1110DA0DC7C173CF3C081898` |

## Author pH Reference Outputs

| File | SHA-256 |
|---|---|
| `author-ph-within-2022-1000perm-metrics.csv` | `EFF983532D5B992EBD47363D0834CB2FF14FD884F77012408B378708EF0B3078` |
| `author-ph-cross-year-1000perm-metrics.csv` | `7C9C4FA671905B356613F51284E4FE20E9035A56971F8A81F3BF7F953318BC8C` |
| `author-ph-3year-fixed-1000perm-metrics.csv` | `DCE0B6E0A1A138EB881BC276FB5F1FB4A8FB5DE5B061D4F59F86C0CD1E591924` |
| `author-ph-3year-average-1000perm-metrics.csv` | `D5FB0E86FE6524D04605E4689A360A6F410E1C8D41BD07EE4CD156D5590BF747` |
| `author-ph-3year-design-perm1.csv` | `E51CD5F35DD251E41F35D9398CBCE103754EE05A1B173F8A703BAF116FCE31B6` |

## Author Ratio Reference Outputs

The author repository does not contain 1000-repeat within-2022 or cross-year Ratio outputs.

| File | SHA-256 |
|---|---|
| `author-ratio-3year-fixed-1000perm-metrics.csv` | `74D02C93ADAE73412011D47DA9DEF5E6ABCB58B4F62D349D6CB1D751CB93B36C` |
| `author-ratio-3year-average-1000perm-metrics.csv` | `F0324E84DDB2F74B8451EFB9791840DF06AA0BBED1417068673013575E7214A4` |
| `author-ratio-3year-design-perm1.csv` | `CB5A91504FE6F31325EBE3DAD50AEFF68D042C9960E3504C4686858E75726F8E` |

## Author Fruit-Mass Reference Outputs

The author repository does not contain a 1000-repeat cross-year fruit-mass output.

| File | SHA-256 |
|---|---|
| `author-fruit-mass-within-2022-1000perm-metrics.csv` | `F7CF077C0EA7859B56BF9A89BA79E5687BD6FB892EAB6B01C34747D4A7F8AED2` |
| `author-fruit-mass-3year-fixed-1000perm-metrics.csv` | `540D34CE2123843A9E3193EF66D4F29A35FD25DFFC57DA548E1AB59137874912` |
| `author-fruit-mass-3year-average-1000perm-metrics.csv` | `1F8BAE5377A4A40812EEB75D02E0237A5F9FE725EA1FF972FDAA06FBFFD4CA3D` |
| `author-fruit-mass-3year-design-perm1.csv` | `6E7A5DD6102F076D06FA686800D546406028B83DF6AA85B641DD5EB1F679B5CD` |

## Author Height Reference Outputs

| File | SHA-256 |
|---|---|
| `author-height-within-2022-1000perm-metrics.csv` | `8E1A3B4863F7E3B4A5E5C5021679C2CA28B0B637884004E6D624FDDF0F4FF56B` |
| `author-height-cross-year-1000perm-metrics.csv` | `3C36AF9BEE953E503C78C8620B38A15360B6E2147DAE9145632E62DE90B52E3B` |
| `author-height-3year-fixed-10perm-metrics.csv` | `B6AAB66676A7FD40662543FB425F429D1FE6DEEB04168657D1B6C376A5924C58` |
| `author-height-3year-average-1000perm-metrics.csv` | `6662B7D3A1921CFF9E806B548BB754818B90A54C1ADA282EE75D80266CE319C4` |
| `author-height-3year-design-perm1.csv` | `37C18C0D396CEFCAF31B8C7D1E11BE440E5E54D4C7A14CA763160179708D9116` |

## Author Bloom-50% Reference Outputs

| File | SHA-256 |
|---|---|
| `author-bloom50-within-2022-1000perm-metrics.csv` | `0EC09030AD4E89968A20FAE48523B0D3355EF9FB1E34946F84B11AD32B1E0491` |
| `author-bloom50-cross-year-1000perm-metrics.csv` | `4074D28C1336A1F062DB7C449F74433893CDD7727011E3DE9648064BED3059FD` |
| `author-bloom50-fixed-1000perm-metrics.csv` | `4AEE17192CE0CFA81E4C5121B0B10A59CEDB2C570A3C67EC8FCFC41F509F16BF` |
| `author-bloom50-average-1000perm-metrics.csv` | `26BF4DD264BF4AD4FB90B0F466AD1087B300797048A52FD5A6AFD1107351F05E` |
| `author-bloom50-3year-design-perm1.csv` | `949F2BEEA69C44FF4ED9D0DB735147FDC75B707771C2FF1238ACF96596198A48` |

## Author Bloom-5% Reference Outputs

| File | SHA-256 |
|---|---|
| `author-bloom5-within-2022-1000perm-metrics.csv` | `DA480CA527AD5752CC376ECA85CCCE654BBBC6B56F87F871B4A2B9EEF54018E8` |
| `author-bloom5-cross-year-1000perm-metrics.csv` | `D2FB2BF9CB10250BC432149C0DA7FDD313B80D04710DFB60C069871C1D599CC7` |
| `author-bloom5-fixed-1000perm-metrics.csv` | `782CF11690B0B48773B2EB25B6C366283CECEDBFECD8914BAC25BAE7E2D8DBEB` |
| `author-bloom5-average-1000perm-metrics.csv` | `4584E78E4487048D577034F5FCAD3ED567AAD1D56FEAAD4A06D7C5CAAF8EE2C5` |
| `author-bloom5-3year-design-perm1.csv` | `FC1CD229B3C1FEA77F54A110D8A8E007D3596EE0620B290C456A9709B5A83138` |

## Author Bloom-95% Reference Outputs

| File | SHA-256 |
|---|---|
| `author-bloom95-within-2022-1000perm-metrics.csv` | `B2455223014E2025E6CCAED45375071432CC29BDA0205EE3F75025E8D99CF0CC` |
| `author-bloom95-cross-year-1000perm-metrics.csv` | `CDB6884B1F7BA5709BF1F9353B558BC81E047486C7B27216ABA646F9748701B5` |
| `author-bloom95-fixed-1perm-metrics.csv` | `13A6868AB119C9F3FBEDD344A12A54D438DB215E03C26E0651BEC81CE8600372` |
| `author-bloom95-average-1000perm-metrics.csv` | `A55963F9C8F9E61ACFCD25D9825F216AB573C20318801E2AC744271CD9F108C7` |
| `author-bloom95-3year-design-perm1.csv` | `1E7E541CA35F17A0B1FD4DD5B4683B41C08BC09B0E120800610F6BDFE299BBD7` |

## Author Bloom-Duration Reference Outputs

| File | SHA-256 |
|---|---|
| `author-bloom-duration-within-2022-1000perm-metrics.csv` | `6267B79DC312B77C5C3AB284CB5327CD437F6C3C0F8FCD2E44E838EA36DB2836` |
| `author-bloom-duration-cross-year-1000perm-metrics.csv` | `2878D384EAB4C9AA7E8118FF9BD0D7650140D11F91D47D28DCEC12BCD9D880D4` |
| `author-bloom-duration-fixed-1perm-metrics.csv` | `CCF0017B23422787809000987BEE5BB8505E19207AFD429216975EA2A19755F7` |
| `author-bloom-duration-average-1perm-metrics.csv` | `F44A73E6F226F09D509B2233F2CF7E656A2473080F77D7934CD4E808319ED9AF` |
| `author-bloom-duration-3year-design-perm1.csv` | `1DC5C8CCB031E4A7679A7AEF77AA3FA8F8316DB63BC9C2B7FD6B24115BFE7216` |

## Author Ripening-50% Reference Outputs

| File | SHA-256 |
|---|---|
| `author-ripe50-within-1000.csv` | `5551D9B13A54799B0B887444860C565E78AFDD1B2C844AC1D2DDD4F267C222FE` |
| `author-ripe50-cross-1000.csv` | `129E205D307B8007B32D5DCE0B34000CABE70A1C2D1F4B572C52962E2E514E68` |
| `author-ripe50-fixed-1000.csv` | `EF108743DC79CBA41576FCAA014CFCE0308390C11C44C549CE82C48735A36B3D` |
| `author-ripe50-average-1000.csv` | `15AAD41852658FA6E496CE8FE8BD86DEB85C3C101E27053F1998BF243C258A7E` |
| `author-ripe50-design-perm1.csv` | `5A918775239486E3661B0BE872BF5585595151C2BFF4769457AC1BFD25A88038` |

## Author Ripening-5% Reference Outputs

| File | SHA-256 |
|---|---|
| `author-ripe5-within-2022-1000perm-metrics.csv` | `A2CB675E0A4BA203F30F4B8F81598B331F634048E2A80CD1B26DAE0D7EBA4FA9` |
| `author-ripe5-cross-year-1000perm-metrics.csv` | `80FBBA64F8EBF561EB2DBACB607A341F5254023852F339F7BB12032A480FC269` |
| `author-ripe5-fixed-1000perm-metrics.csv` | `C5E43DB62E29A188E0D4DF36988348743286D95DA9BA7AA297FED569C429A474` |
| `author-ripe5-average-1000perm-metrics.csv` | `36FFFA04BBBCCCA80FC0B90700172691DCB60C8BC0D7339E7513F45A06690AA7` |
| `author-ripe5-3year-design-perm1.csv` | `D7AB33F3FBD8488D167548AFA890B5C5E5937A23F290E52E027FD051F649E03C` |

## Author Ripening-95% Reference Outputs

| File | SHA-256 |
|---|---|
| `author-ripe95-within-2022-1000perm-metrics.csv` | `C49BB739A7ED3498FF75729294E91818CA36C2148AEAE5C4B1DDBBDF6756CCC5` |
| `author-ripe95-cross-year-1000perm-metrics.csv` | `46604D203DD0B1B52E17A4496B0C0E7B33E9708D7FB94371BD2080D4EEABBB86` |
| `author-ripe95-fixed-1000perm-metrics.csv` | `ED8B43F0B251BA56F1FA638D9C39F763591985FE45D97B002FD44486AC47FB8A` |
| `author-ripe95-average-1000perm-metrics.csv` | `6200AC279A0E9E9EAACFE53D2FD248C2AC4ED692358099DE288970942B89EE73` |
| `author-ripe95-3year-design-perm1.csv` | `EB86C8F3DB81521DC133CA5A7C4DCCEB3F61CC1AAE28A3E84D13453E694EEC76` |

## Author Ripening-Duration Reference Outputs

The fixed-effect and averaged references exist only as single published repeats and are labelled as such in every report.

| File | SHA-256 |
|---|---|
| `author-ripe-duration-within-2022-1000perm-metrics.csv` | `70A0218382D178E06DA982C02BCF0053A8A87CBB2BF8F092C46FDD4D3609D281` |
| `author-ripe-duration-cross-year-1000perm-metrics.csv` | `764D7F6859A12A2784363773F5740EA076D0752BB8459C7C3EDB92F0B0FD005E` |
| `author-ripe-duration-fixed-1perm-metrics.csv` | `15C1EEE215BE8CC739B7850A82423167B83EADB3A19AC0697F32331DE9A8051A` |
| `author-ripe-duration-average-1perm-metrics.csv` | `A7D2356304B977DCD42EB569562D07C53DFE26AC8216385CB43FA4701CA993AD` |
| `author-ripe-duration-3year-design-perm1.csv` | `2014A621595DF3E21D858DF32C80865981AB4B38183DFA7A6A899B18B42A1132` |

## Author Interval-Trait Reference Outputs

The author published two 1000-repeat configurations for the ripening 5% -> 50% within-year and cross-year modes. Both are kept; the report compares against both.

| File | SHA-256 |
|---|---|
| `author-ripe05toRipe50-within-2022-1000perm-metrics.csv` | `B82FC54A4EFD964CC685FE07C2DE91CA0953A7B456D28F725D8CB31C6EB05AC3` |
| `author-ripe05toRipe50-within-2022-alt-1000perm-metrics.csv` | `3FEB66A8C6484363248548F0A51E65742B96584FB6EDFD69E1EA330933BB2826` |
| `author-ripe05toRipe50-cross-year-1000perm-metrics.csv` | `351D03E1251061D11CC0CF79E7337D80BC67A7F7F5B1A58BC69A5988096E7B2F` |
| `author-ripe05toRipe50-cross-year-alt-1000perm-metrics.csv` | `C7B46EB5530BA8FD4AD323A03A958DC901E1C579B9048B01D4C446937F3419A3` |
| `author-ripe05toRipe50-fixed-1000perm-metrics.csv` | `E60D26F58EA09931638AB2944DDE36ED15BA889C51626F4842EB76AE6FABFAF7` |
| `author-ripe05toRipe50-average-1000perm-metrics.csv` | `C6E30B345CA66AAC0A42FC90B34418C0723C6D4DA35260A9D9292AF8B0E4D646` |
| `author-ripe05toRipe50-3year-design-perm1.csv` | `366923B839F3E54E30A3EEF4D2D12F7FA7979C836CDF6A5A605863D46873FF22` |
| `author-ripe50toRipe95-within-2022-1000perm-metrics.csv` | `7C5B2D2F1A7467CA4A179EBD5C95CCE824AB28D0D156DD8BA7526EDA7079E147` |
| `author-ripe50toRipe95-cross-year-1000perm-metrics.csv` | `65111D8C377799340B3176586DC8B1E32D5EA19597F9C27A1FB3A491ACD5EDF0` |
| `author-ripe50toRipe95-fixed-1perm-metrics.csv` | `E35F5BF67D3259C1176D7E2BD13B4B2E976B8FA50788CA70E734552939BD99A0` |
| `author-ripe50toRipe95-average-1perm-metrics.csv` | `085F499443B992D642D4831B672E490332A1E44ADA69284AC7A1E9C51C8832AA` |
| `author-ripe50toRipe95-3year-design-perm1.csv` | `DBE9AC2888E0A1F67F53D87070038AE9FA00C0237E0C905CF259CEB227F2AE56` |
| `author-bloom50ToRipe50-within-2022-1000perm-metrics.csv` | `7F3EC836BD742BA92606903B2791024B6D7186775A8462C28CA7BEE5E1CDA22B` |
| `author-bloom50ToRipe50-cross-year-1000perm-metrics.csv` | `F208F0FE513D3F67C78683E77C583D0E4C36E422733C7D8EA2EE6FBC1EBC76A1` |
| `author-bloom50ToRipe50-fixed-1perm-metrics.csv` | `7BB4A935F42D8BE0AA0340D23509FD3FD5F6EE8AA03243A5BC3F5B336918E692` |
| `author-bloom50ToRipe50-average-1perm-metrics.csv` | `3273D86CDE5A97625EBF88B809D4C0916F583E6069DC892F7E27550D74530762` |
| `author-bloom50ToRipe50-3year-design-perm1.csv` | `3880ED269CC8BA2C56A82DFCB5B74DF29DCB1755806F0D6B17FB76A8D81D778E` |
| `author-bloom95ToRipe05-within-2022-1000perm-metrics.csv` | `847E1648382454CA8497902EA8D7EE295C2DE80E9BD870A15D17AB401807BBE6` |
| `author-bloom95ToRipe05-cross-year-1000perm-metrics.csv` | `3578C814AE6934450DB4131BF1092155A805DB424C8EFA61552729AE92316BC6` |
| `author-bloom95ToRipe05-fixed-1perm-metrics.csv` | `9BCC8BD4620645134BCD45D4B90D11D483BC8F32C0FD0DD9F21B7D231768376D` |
| `author-bloom95ToRipe05-average-1perm-metrics.csv` | `8700444050AE8F65201C1BC19AA4296483947415F35F49E67CB944B54CDDF2DB` |
| `author-bloom95ToRipe05-3year-design-perm1.csv` | `F0E4E499C3DEA6993899AD54A44D4E7F8DDC1AB786DE2493960232732DF580DE` |
