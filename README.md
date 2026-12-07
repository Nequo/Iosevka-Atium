# Iosevka Atium

Custom Iosevka build.

## Building

First create the docker image to build in:
```
git clone --depth 1 https://github.com/be5invis/Iosevka.git
cd Iosevka/docker
docker build -t=fontcc .
```

Back in this repo, this will use private-build-plans.toml to build the ttf variants:
```
docker run -it --rm -v $PWD:/work fontcc ttf::IosevkaAtium --jCmd=4
```

Each build job can use over 1 GB of RAM at peak; `--jCmd` caps how many run in parallel so the Docker VM doesn't run out of memory.

## Specimen

![Iosevka Atium specimen](images/specimen.png)

After a build, regenerate it from the fonts in `dist/` with [pixi](https://pixi.sh):
```
pixi run specimen
```
